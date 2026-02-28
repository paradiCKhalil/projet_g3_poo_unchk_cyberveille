#!/usr/bin/env python3
"""
Lanceur automatique pour la Plateforme de Cyberveille PME
Groupe 3 - Master SRIV - UNCHK
"""

import os
import sys
import subprocess
import time
import webbrowser
import threading
import socket
from pathlib import Path

def print_banner():
    banner = """
    ╔═══════════════════════════════════════════════╗
    ║      PLATEFORME DE CYBERVEILLE POUR PME       ║
    ║   Projet du Groupe 3 - Master SRIV - UNCHK    ║
    ║          Année universitaire 2023-2024        ║
    ║        Encadrement Mr. Khalifa SYLLA          ║
    ║                       |                       ║
    ║                       |                       ║
    ║   Lancement automatique de l'application...   ║
    ╚═══════════════════════════════════════════════╝
    """
    print(banner)

def check_python():
    try:
        subprocess.run([sys.executable, "--version"], check=True, capture_output=True)
        print("Python détecté")
        return True
    except subprocess.CalledProcessError:
        print("ERREUR: Python n'est pas correctement installé")
        return False

def install_dependencies():
    print("📦 Installation des dépendances...")
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "conf_command.txt"
        ], check=True)
        print("Dépendances installées avec succès")
        return True
    except subprocess.CalledProcessError:
        print("❌ ERREUR: Échec de l'installation des dépendances")
        return False

def is_port_available(port):
    """Vérifie si un port est disponible"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(('0.0.0.0', port))
            return True
        except OSError:
            return False

def find_available_port():
    """Trouve un port disponible parmi la liste"""
    ports = [8000, 1944, 4419, 4914, 4119, 4191, 1449, 1494, 9144, 9114]
    for port in ports:
        if is_port_available(port):
            return port
    return None

def start_server():
    print("DÉMARRAGE DU SERVEUR FASTAPI...")
    
    # Trouver un port disponible
    port = find_available_port()
    if port is None:
        print("❌ ERREUR: Aucun port disponible")
        return None
    
    print(f"🔌 Port {port} disponible - Lancement du serveur...")
    print(f"L'application sera accessible sur: http://localhost:{port}")
    
    def run_server():
        subprocess.run([
            sys.executable, "-c",
            f"""
import sys
sys.path.insert(0, '.')
from main import app
import uvicorn
print('🚀 Serveur Cyberveille lancé sur le port {port}')
uvicorn.run(app, host='0.0.0.0', port={port}, log_level='critical')
"""
        ])
    
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Attendre que le serveur soit prêt
    time.sleep(8)
    return port

def open_browser_fullscreen(port=8000):
    print("🌐 Lancement de la Plateforme de CYBERVEILLE POUR PME...")
    
    url = f"http://localhost:{port}"
    
    # Essayer d'ouvrir avec des options de plein écran selon le navigateur
    try:
        # Chrome/Chromium
        chrome_path = None
        
        # Chercher Chrome dans différents emplacements
        possible_paths = [
            "C:/Program Files/Google/Chrome/Application/chrome.exe",
            "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
            "/usr/bin/google-chrome",
            "/usr/bin/chromium-browser",
            "/usr/bin/chromium",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium"

        ]
        
        for path in possible_paths:
            if Path(path).exists():
                chrome_path = path
                break
        
        if chrome_path:
            # Ouvrir Chrome en mode kiosk (plein écran)
            subprocess.Popen([
                chrome_path,
                "--kiosk",           
                "--fullscreen",      
                "--disable-web-security",  
                "--disable-extensions",   
                "--new-window",
                url
            ])
            print("Plateforme de CYBERVEILLE POUR PME ouvert (Chrome)")
        else:
            # Fallback: ouvrir avec le navigateur par défaut
            webbrowser.open(url)
            print("Plateforme de CYBERVEILLE POUR PME ouvert - Appuyez sur F11 pour le plein écran")
            
    except Exception as e:
        print(f"❌ Erreur lors de l'ouverture de la plateforme de CYBERVEILLE POUR PME: {e}")
        webbrowser.open(url)
        print("Plateforme de CYBERVEILLE POUR PME ouvert - Appuyez manuellement sur F11 pour le plein écran")

def main():
    """Fonction principale"""
    print_banner()
    
    # Vérifier le répertoire courant
    if not Path("main.py").exists():
        print("❌ ERREUR: Le fichier main.py n'est pas trouvé dans le répertoire courant")
        print("   Assurez-vous d'exécuter ce script depuis la racine du projet (contenant main.py)")
        input("Appuyez sur Entrée pour quitter...")
        return
    
    # Étapes d'initialisation
    if not check_python():
        return
    
    if not install_dependencies():
        return
    
    port = start_server()
    if port is None:
        return
    
    open_browser_fullscreen(port)
    
    print("\n" + "="*50)
    print("Serveur démarré avec succès!")
    print(f"Accédez à: http://localhost:{port}")
    print("Plateforme de CYBERVEILLE POUR PME ouvert en mode plein écran")
    print("⏹ Pour arrêter: Fermez le navigateur puis Ctrl+C")
    print("="*50)
    
    # Garder le script en vie
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n Arrêt de la Plateforme de CYBERVEILLE POUR PME...")

if __name__ == "__main__":
    main()