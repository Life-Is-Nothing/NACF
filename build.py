#!/usr/bin/env python3
"""Generate the static NACF portfolio from the tool inventory below."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent

TOOLS = [
    # NACF creations
    dict(group="nacf", name="ANON227 Pro", version="v1.3.8", category="Confidentialité", status="Public — téléchargeable", tone="public",
         summary="Application bureau native qui route le TCP et le DNS du système via Tor, avec kill switch nftables et restauration réseau à la fermeture.",
         features=["Globe du circuit TOI → Guard → Middle → Exit", "Choix du pays de sortie et bridges personnels", "Profils OSINT, CTF, Navigation, Strict et Personnalisé", "Test de fuites, historique local et rapports HTML/PDF avec IP masquées", "Aucun daemon : arrêt propre et restauration du réseau"],
         platform="Ubuntu / Debian amd64 · GTK4 · Tor · nftables · PolicyKit",
         install="sudo apt install ./ANON227_1.3.8_amd64.deb\n# Puis lancer ANON227 depuis le menu Applications",
         limits="UDP et IPv6 publics bloqués pendant la protection. Tor ralentit la navigation, certains sites bloquent ses sorties et un compte connecté reste identifiable. Kali n’est pas encore testé.",
         links=[("Télécharger la Release", "https://github.com/Life-Is-Nothing/ANON227/releases/tag/v1.3.8"), ("Code source", "https://github.com/Life-Is-Nothing/ANON227")]),
    dict(group="nacf", name="HARMATTAN", version="v3.23.8", category="Audit réseau", status="Projet NACF — accès sur demande", tone="project",
         summary="Suite locale de reconnaissance et d’audit pour réseaux autorisés, pensée pour les petites structures et les environnements à ressources limitées.",
         features=["Découverte ARP et profils Nmap", "Topologie interactive et score de surface d’attaque", "Corrélation CVE et détection des changements", "Capture de trafic, exports PCAP/CSV", "Rapports HTML, PDF et DOCX avec logos NACF/client importables"],
         platform="Linux · Python/Flask · interface locale 127.0.0.1:8088",
         install="python3 -m venv venv\nvenv/bin/pip install -r requirements.txt\n./harmattan.sh\n# Ouvrir http://127.0.0.1:8088/login",
         limits="Autorisation écrite obligatoire. Certaines fonctions exigent des privilèges réseau. Ne jamais exposer l’interface sur Internet et changer immédiatement le mot de passe initial.",
         links=[]),
    dict(group="nacf", name="KHAMSIN", version="v1.0", category="Audit réseau", status="Prototype en validation", tone="prototype",
         summary="Successeur expérimental d’Harmattan pour la reconnaissance réseau locale et la visualisation des hôtes.",
         features=["Scan ARP avec Scapy et persistance des hôtes", "Scans Nmap et file de tâches asynchrone", "Progression en direct", "Exports CSV, XLSX, DOCX et PDF", "Rôles, CSRF, CSP et limitation de débit"],
         platform="Linux · interface locale 127.0.0.1:8089",
         install="# Installation publique en cours de stabilisation.\n# Aucun paquet public validé pour le moment.",
         limits="Prototype non présenté comme téléchargeable. Usage local et autorisé uniquement ; la procédure d’installation doit encore être corrigée et testée de bout en bout.",
         links=[]),
    dict(group="nacf", name="SAHEL SENTINEL", version="v1.4.8", category="Détection", status="Projet NACF — présentation", tone="project",
         summary="Plateforme légère de détection, d’audit et de réponse aux incidents pour PME et ONG d’Afrique de l’Ouest.",
         features=["Inventaire du réseau local /24", "Alertes cartographiées MITRE ATT&CK", "Corrélation CVE, CVSS, EPSS et KEV", "Leurres SSH/Telnet basse interaction", "Playbooks, sauvegarde chiffrée et rapports PDF/HTML/CSV/JSON"],
         platform="Python 3, bibliothèque standard · interface locale 127.0.0.1:8090",
         install="cd sahel-sentinel\n./sentinel.sh\n# Ou : python3 sentinel.py\n# Ouvrir http://127.0.0.1:8090",
         limits="Découverte limitée au réseau local /24. Les estimations et indications de conformité ne remplacent pas un audit certifié. Autorisation écrite requise.",
         links=[]),
    dict(group="nacf", name="SAHEL SOC", version="v1.3.1", category="SOC", status="Projet NACF — présentation", tone="project",
         summary="Centre d’opérations de sécurité local alimenté par Cowrie, Harmattan, SENTINEL et les journaux du système.",
         features=["Incidents et sessions Cowrie regroupées", "Cartes géographiques réelles Natural Earth", "Règles Sigma en français et corrélation MITRE", "Playbooks avec approbation humaine", "Rôles, 2FA TOTP, sauvegardes chiffrées et rapports"],
         platform="Python 3 · SQLite locale · interface 127.0.0.1:8091",
         install="./soc.sh\n# Ouvrir http://127.0.0.1:8091",
         limits="Ce n’est pas un EDR. L’agent lit des journaux locaux et ne scanne pas le réseau. Aucune action système n’est automatique sans approbation.",
         links=[]),
    dict(group="nacf", name="SAHEL SPIDER", version="v1.0.0", category="Reconnaissance", status="Projet NACF — présentation", tone="project",
         summary="Reconnaissance de domaines en français, adaptée au Niger et à l’Afrique de l’Ouest.",
         features=["38 modules de reconnaissance", "Phishing Mobile Money et typosquatting", "Usurpation de marque et surveillance", "Score transparent et cartes réelles", "Historique, comparaison, rapports PDF/JSON et résumé en haoussa"],
         platform="Linux / Python · interface locale 127.0.0.1:8092 · CLI",
         install="python3 -m venv .venv\nsource .venv/bin/activate\npip install -r requirements.txt\n./sahel-spider.sh\n# Ouvrir http://127.0.0.1:8092",
         limits="Domaines autorisés par écrit uniquement. La géolocalisation IP reste approximative et un CDN peut masquer l’origine. Basé sur KUMO de karim852 — licence MIT.",
         links=[]),
    dict(group="nacf", name="SAHEL MOON", version="v1.0.0", category="Pentest web", status="Projet NACF — présentation", tone="project",
         summary="Pentest web léger et non destructif, assisté par agents et IA locale optionnelle.",
         features=["Reconnaissance web, en-têtes, cookies et CORS", "TLS, endpoints sensibles, API, GraphQL et Swagger", "Secrets JavaScript masqués et technologies CMS", "Surface phishing Mobile Money", "Graphe de chemins d’attaque et rapports PDF/JSON/Markdown"],
         platform="Ubuntu/Linux léger · Python · interface locale 127.0.0.1:8093",
         install="unzip SAHEL-MOON-v1.0.0.zip -d ~/sahel-moon\ncd ~/sahel-moon\n./sahel-moon.sh\n# Ouvrir http://127.0.0.1:8093",
         limits="Laboratoire local ou cible autorisée par écrit uniquement. Pas d’exploit destructeur, de persistance ni d’extraction de données.",
         links=[]),
    dict(group="nacf", name="CyberSens", version="SaaS en développement", category="Sensibilisation", status="Service NACF — démo sur demande", tone="service",
         summary="Sensibilisation des employés de PME et d’ONG par simulations contrôlées et formations adaptées au contexte africain.",
         features=["Scénarios e-mail et WhatsApp", "Phishing et arnaques Mobile Money", "Double approbation avant campagne", "Page de formation après interaction", "Suivi des résultats et rapports PDF"],
         platform="Service web/SaaS · démonstration contrôlée",
         install="# Service hébergé : aucune installation publique.\n# Démonstration uniquement sur demande et périmètre écrit.",
         limits="Aucun envoi réel sans autorisation écrite, périmètre défini et double approbation. CyberSens ne collecte jamais de mots de passe.",
         links=[]),
    dict(group="nacf", name="Netmap", version="2.0.0", category="Cartographie", status="Prototype en validation", tone="prototype",
         summary="Observatoire et cartographie de réseau local avec interface web temps réel.",
         features=["Découverte et empreinte des appareils", "Scans de ports par profils", "Empreinte web/TLS et corrélation CVE", "Score de risque, topologie et historique", "Exports HTML, CSV, Markdown et JSON"],
         platform="Python ≥ 3.10 · interface locale 127.0.0.1:8471",
         install="python3 -m pip install .\n./netmap serve\n# Variante capture/ARP : python3 -m pip install .[full]",
         limits="Prototype en revalidation avec données réelles. Autorisation écrite obligatoire ; certaines fonctions demandent des privilèges élevés.",
         links=[]),

    # Tools used
    dict(group="arsenal", name="Burp Suite Community", version="Outil principal web", category="Pentest web", status="Utilisé", tone="used",
         summary="Proxy d’interception HTTP/HTTPS pour tester manuellement les applications web autorisées.",
         features=["Interception et modification des requêtes", "Repeater, historique et comparaison de réponses", "Decoder et analyse des sessions", "Vérification authentification/autorisation", "Preuves techniques pour rapports"],
         platform="Linux, Windows, macOS · installateur PortSwigger",
         install="# 1. Télécharger l’installateur Linux x64 officiel\n# 2. Vérifier son SHA-256 sur la page PortSwigger\nchmod +x ./<installateur-burp-linux>\n./<installateur-burp-linux>",
         limits="La version Community ne remplace pas toutes les fonctions automatisées de Professional. Tester uniquement les applications et périmètres autorisés.",
         links=[("Téléchargement officiel", "https://portswigger.net/burp/downloads"), ("Documentation", "https://portswigger.net/burp/documentation/desktop/getting-started/download-and-install")]),
    dict(group="arsenal", name="Nmap", version="Audit réseau", category="Réseau", status="Utilisé", tone="used",
         summary="Découverte d’hôtes, ports, services et versions pour cartographier une surface d’exposition autorisée.",
         features=["Découverte d’hôtes", "Détection de ports et services", "Identification de versions", "Scripts NSE", "Comparaison avant/après durcissement"],
         platform="Linux, Windows, macOS",
         install="sudo apt update\nsudo apt install nmap\nnmap --version",
         limits="Un port ouvert ne prouve pas une vulnérabilité. Utiliser un rythme prudent et uniquement sur des cibles autorisées.",
         links=[("Site officiel", "https://nmap.org/"), ("Installation Linux", "https://nmap.org/book/inst-linux.html")]),
    dict(group="arsenal", name="Wireshark", version="Analyse réseau", category="Forensique réseau", status="Utilisé", tone="used",
         summary="Capture et analyse de paquets pour comprendre le comportement réel d’un service ou diagnostiquer un réseau.",
         features=["Suivi de conversations TCP/UDP", "Diagnostic DNS, DHCP, TLS et HTTP", "Filtres d’affichage avancés", "Investigation d’anomalies", "Preuves techniques en laboratoire"],
         platform="Linux, Windows, macOS",
         install="sudo apt update\nsudo apt install wireshark\nsudo usermod -aG wireshark \"$USER\"\n# Fermer puis rouvrir la session",
         limits="Les captures peuvent contenir des données sensibles. Capturer seulement avec autorisation, filtrer tôt et protéger les fichiers PCAPNG.",
         links=[("Téléchargement officiel", "https://www.wireshark.org/download.html")]),
    dict(group="arsenal", name="Tor", version="Confidentialité", category="Réseau", status="Utilisé", tone="used",
         summary="Acheminement du trafic configuré à travers des circuits Tor Guard, Middle et Exit, avec bridges si nécessaire.",
         features=["Réduction de l’exposition de l’IP réelle", "Circuits à trois relais", "Bridges et transports enfichables", "Base technique d’ANON227", "Tests de fuites IP/DNS"],
         platform="Linux, Windows, macOS, Android",
         install="# Suivre le dépôt officiel du Tor Project pour ta distribution.\n# Sur Debian/Ubuntu, après ajout du dépôt officiel :\nsudo apt update\nsudo apt install tor deb.torproject.org-keyring",
         limits="Tor ne rend pas automatiquement tout le système anonyme. Une application mal configurée peut contourner Tor ou fuiter le DNS.",
         links=[("Guide officiel", "https://support.torproject.org/little-t-tor/getting-started/installing/")]),
    dict(group="arsenal", name="Cowrie", version="Honeypot", category="Détection", status="Utilisé", tone="used",
         summary="Honeypot SSH/Telnet qui journalise les tentatives, commandes et sessions dans un faux environnement isolé.",
         features=["Faux shell interactif", "Journal des authentifications et commandes", "Collecte d’indicateurs d’attaque", "Alimentation de SAHEL SOC", "Apprentissage des techniques automatisées"],
         platform="Linux · Python · utilisateur dédié non-root",
         install="sudo apt update\nsudo apt install python3-venv build-essential libssl-dev libffi-dev\n# Créer un utilisateur dédié, puis dans son compte :\npython3 -m venv cowrie-env\nsource cowrie-env/bin/activate\npython -m pip install cowrie\ncowrie init\ncowrie start",
         limits="Isoler le honeypot, ne jamais le lancer en root et traiter tout fichier téléchargé par un attaquant comme potentiellement malveillant.",
         links=[("Documentation officielle", "https://docs.cowrie.org/en/latest/INSTALL.html")]),
    dict(group="arsenal", name="UFW", version="Pare-feu", category="Durcissement", status="Utilisé", tone="used",
         summary="Interface simple de gestion du pare-feu Linux pour réduire la surface exposée d’une machine.",
         features=["Politiques par défaut", "Règles par port, protocole et source", "Profils d’applications", "Contrôle des services locaux", "Durcissement de poste Ubuntu"],
         platform="Ubuntu / Debian",
         install="sudo apt update\nsudo apt install ufw\nsudo ufw status verbose\n# Autoriser d’abord le vrai port SSH avant activation à distance",
         limits="Une mauvaise règle peut couper l’accès distant. UFW ne remplace ni les mises à jour ni l’authentification forte.",
         links=[("Documentation Ubuntu", "https://documentation.ubuntu.com/security/security-features/network/firewall")]),
    dict(group="arsenal", name="Fail2Ban", version="Anti-brute-force", category="Durcissement", status="Utilisé", tone="used",
         summary="Surveillance des journaux et bannissement temporaire des adresses qui multiplient les échecs d’authentification.",
         features=["Détection des échecs répétés", "Bannissement temporaire par pare-feu", "Protection SSH", "Réglages locaux séparés", "Complément aux clés SSH et au MFA"],
         platform="Linux · systemd · nftables/iptables",
         install="sudo apt update\nsudo apt install fail2ban nftables python3-systemd\nsudo systemctl enable --now fail2ban\nsudo fail2ban-client -t\nsudo fail2ban-client status",
         limits="Ne bloque pas une attaque très distribuée et peut bannir l’administrateur si mal réglé. Il complète les clés SSH, le MFA et les mises à jour.",
         links=[("Guide d’installation", "https://github.com/fail2ban/fail2ban/wiki/How-to-install-fail2ban-packages")]),
    dict(group="arsenal", name="OpenCode", version="Agent de code", category="Développement", status="Utilisé", tone="used",
         summary="Agent IA de programmation dans le terminal pour explorer, corriger et prototyper du code sous contrôle humain.",
         features=["Lecture et modification de code", "Aide au débogage", "Génération de scripts", "Exploration de projets", "Prototypage rapide"],
         platform="Linux, macOS, Windows/WSL",
         install="# Vérifier d’abord la version déjà installée.\n# Installation officielle actuelle :\ncurl -fsSL https://opencode.ai/v2/install | bash",
         limits="Selon le fournisseur, prompts et code peuvent quitter la machine. Ne jamais ouvrir un dossier contenant clés, mots de passe ou données client sans contrôle du périmètre.",
         links=[("Documentation officielle", "https://opencode.ai/docs")]),
    dict(group="arsenal", name="Agentic Bug Hunter", version="Standalone", category="Bug bounty", status="Utilisé en labo", tone="used",
         summary="Assistant IA en ligne de commande pour structurer reconnaissance, validation et rapport dans un périmètre autorisé.",
         features=["Reconnaissance assistée", "Recherche de vulnérabilités", "Validation des résultats", "Préparation de rapports", "Mode standalone avec fournisseur LLM"],
         platform="Linux · Python · fournisseur LLM configurable",
         install="git clone https://github.com/Awarexone/Agentic-Bug-Hunter.git\ncd Agentic-Bug-Hunter\n./install.sh --agent standalone\nbughunter setup\nbughunter help",
         limits="Un résultat IA n’est pas une preuve : reproduire et valider manuellement. Laboratoire, programme de bug bounty ou autorisation écrite uniquement.",
         links=[("Dépôt officiel", "https://github.com/Awarexone/Agentic-Bug-Hunter")]),

    # Evaluation
    dict(group="evaluation", name="Stalker-Search", version="En évaluation", category="OSINT défensif", status="Essai en cours", tone="prototype",
         summary="Scanner OSINT local pour rechercher l’exposition publique associée à un nom, un e-mail ou un téléphone.",
         features=["Profils et documents publics", "Google dorks et API publiques", "Auto-audit d’empreinte numérique", "Interface locale", "Pistes à vérifier manuellement"],
         platform="Linux x64 · Rust / binaire de Release",
         install="# Option légère : binaire Linux x64 depuis les Releases\nchmod +x ./stalker-search-linux-x86_64\n./stalker-search-linux-x86_64\n# Interface locale annoncée : http://127.0.0.1:7878",
         limits="Les identifiants recherchés sont envoyés aux moteurs et API interrogés. Homonymes et faux positifs fréquents. Soi-même ou autorisation explicite uniquement.",
         links=[("Dépôt officiel", "https://github.com/Venky7514/Stalker-Search"), ("Releases", "https://github.com/Venky7514/Stalker-Search/releases")]),
    dict(group="evaluation", name="Aliens_eye", version="En évaluation", category="OSINT défensif", status="Essai en cours", tone="prototype",
         summary="Scanner de noms d’utilisateur sur de nombreuses plateformes, avec corrélation et exports.",
         features=["Recherche de pseudonymes", "Détection assistée", "Corrélation de profils", "Exports JSON, CSV, HTML et Markdown", "Audit d’empreinte numérique autorisé"],
         platform="Linux · Python · environnement virtuel",
         install="python3 -m venv ~/.venvs/aliens-eye\nsource ~/.venvs/aliens-eye/bin/activate\npython -m pip install --upgrade pip\npython -m pip install aliens-eye\naliens_eye --help",
         limits="Un profil trouvé ne prouve pas son propriétaire. Vérifier chaque résultat et respecter les conditions des plateformes.",
         links=[("Dépôt officiel", "https://github.com/arxhr007/Aliens_eye")]),
    dict(group="evaluation", name="Robin", version="Veille technologique", category="OSINT dark web", status="Non installé", tone="prototype",
         summary="Outil OSINT dark web assisté par LLM : reformulation de requête, recherche via Tor, filtrage et synthèse.",
         features=["Requêtes améliorées par LLM", "Moteurs dark web via Tor", "Filtrage des résultats", "Synthèse d’enquête", "Pistes de suivi et mode MCP"],
         platform="Docker · Tor · clé API LLM ou modèle local",
         install="docker pull apurvsg/robin:latest\n# Préparer un .env local, puis lancer en local uniquement :\ndocker run --rm -v \"$(pwd)/.env:/app/.env\" \\\n  --add-host=host.docker.internal:host-gateway \\\n  -p 127.0.0.1:8501:8501 apurvsg/robin:latest",
         limits="Non installé et non utilisé en mission. Les appels au fournisseur LLM partent directement et peuvent contenir des requêtes sensibles. Vérifier indépendamment toute source.",
         links=[("Dépôt officiel", "https://github.com/apurvsinghgautam/robin")]),

    # Professional reference tools recommended by NACF (not claimed as daily tools)
    dict(group="reference", name="Velociraptor", version="DFIR / EDR open source", category="Réponse à incident", status="Référence recommandée", tone="service",
         summary="Plateforme de visibilité endpoints et de chasse aux menaces : collecte ciblée, requêtes VQL, artefacts et réponse à incident à grande échelle.",
         features=["Collecte d’artefacts Windows, Linux et macOS", "Requêtes VQL personnalisables", "Chasse aux indicateurs sur le parc", "Timeline et preuves d’investigation", "Déploiement serveur + agents"],
         platform="Serveur Linux/Windows · agents multiplateformes",
         install="# Télécharger le binaire officiel depuis les Releases GitHub\nchmod +x ./velociraptor-*\n./velociraptor-* gui\n# Pour un vrai déploiement : suivre le guide serveur officiel",
         limits="Très puissant : déployer uniquement sur un parc autorisé, protéger l’accès serveur et tester les artefacts en laboratoire avant production.",
         links=[("Documentation officielle", "https://docs.velociraptor.app/"), ("Releases", "https://github.com/Velocidex/velociraptor/releases")]),
    dict(group="reference", name="Wazuh", version="SIEM / XDR open source", category="SOC", status="Référence recommandée", tone="service",
         summary="Plateforme SIEM/XDR pour centraliser journaux, détecter les attaques, contrôler l’intégrité des fichiers et évaluer la conformité.",
         features=["Agents endpoints et collecte de journaux", "Règles de détection et alertes", "File Integrity Monitoring", "Vulnérabilités et conformité", "Tableaux de bord SOC"],
         platform="Serveur Linux · Docker/VM · agents multiplateformes",
         install="# Installation lourde : VM ou serveur dédié, pas un petit poste\n# Suivre le guide officiel Wazuh pour Docker ou paquets Linux\n# Puis déployer les agents sur les machines autorisées",
         limits="Consomme beaucoup de RAM et de disque. À installer sur serveur/VM dédiée, avec sauvegarde et contrôle d’accès strict.",
         links=[("Documentation officielle", "https://documentation.wazuh.com/"), ("Dépôt officiel", "https://github.com/wazuh/wazuh")]),
    dict(group="reference", name="Zeek", version="Analyse réseau", category="Détection réseau", status="Référence recommandée", tone="service",
         summary="Moteur d’analyse réseau qui transforme le trafic en journaux riches : connexions, DNS, HTTP, TLS, fichiers et anomalies.",
         features=["Journaux réseau structurés", "Analyse DNS, HTTP, TLS et fichiers", "Scripts de détection personnalisés", "Forensique réseau", "Intégration SIEM"],
         platform="Linux · capteur réseau dédié recommandé",
         install="# Installer depuis les paquets officiels Zeek pour ta distribution\n# Vérifier ensuite :\nzeek --version\n# Tester sur un PCAP de laboratoire avant capture réelle",
         limits="Exige un point de capture adapté et une bonne gestion du volume de journaux. Capture uniquement avec autorisation.",
         links=[("Documentation officielle", "https://docs.zeek.org/"), ("Site officiel", "https://zeek.org/")]),
    dict(group="reference", name="Suricata", version="IDS / IPS", category="Détection réseau", status="Référence recommandée", tone="service",
         summary="Système de détection et prévention d’intrusion haute performance, avec règles, alertes et extraction de métadonnées réseau.",
         features=["Détection par signatures", "Mode IDS ou IPS", "Journaux EVE JSON", "Analyse TLS, HTTP et DNS", "Règles Emerging Threats / Suricata"],
         platform="Linux · capteur réseau ou passerelle",
         install="sudo apt update\nsudo apt install suricata\nsuricata --build-info\n# Configurer l’interface et les règles avant activation",
         limits="Le mode IPS peut bloquer du trafic légitime. Commencer en IDS, régler les règles et surveiller les faux positifs.",
         links=[("Documentation officielle", "https://docs.suricata.io/"), ("Site officiel", "https://suricata.io/")]),
    dict(group="reference", name="Sigma", version="Règles de détection", category="Threat hunting", status="Référence recommandée", tone="service",
         summary="Format universel de règles de détection pour journaux, convertible vers de nombreux SIEM et outils d’investigation.",
         features=["Règles lisibles en YAML", "Conversion vers SIEM", "Bibliothèque communautaire", "Cartographie MITRE ATT&CK", "Détection portable et partageable"],
         platform="Python · CLI · SIEM compatibles",
         install="python3 -m venv ~/.venvs/sigma\nsource ~/.venvs/sigma/bin/activate\npython -m pip install sigma-cli\nsigma version",
         limits="Une règle n’est utile que si les journaux contiennent les bons champs. Tester chaque règle sur des données réelles de laboratoire.",
         links=[("Dépôt officiel", "https://github.com/SigmaHQ/sigma"), ("Documentation", "https://sigmahq.io/")]),
    dict(group="reference", name="YARA", version="Chasse malware", category="Forensique", status="Référence recommandée", tone="service",
         summary="Moteur de règles pour identifier fichiers et processus malveillants à partir de motifs textuels, binaires et conditions logiques.",
         features=["Règles de détection malware", "Scan de fichiers et dossiers", "Recherche de motifs binaires", "Classification d’échantillons", "Intégration DFIR"],
         platform="Linux, Windows, macOS",
         install="sudo apt update\nsudo apt install yara\nyara --version",
         limits="Manipuler les échantillons suspects uniquement en VM isolée. Une correspondance YARA doit être confirmée par analyse.",
         links=[("Documentation officielle", "https://yara.readthedocs.io/"), ("Dépôt officiel", "https://github.com/VirusTotal/yara")]),
    dict(group="reference", name="Volatility 3", version="Forensique mémoire", category="DFIR", status="Référence recommandée", tone="service",
         summary="Framework d’analyse de dumps mémoire pour retrouver processus, connexions, injections, rootkits et traces d’attaque.",
         features=["Analyse de mémoire RAM", "Processus et DLL", "Connexions réseau historiques", "Détection d’injections", "Plugins d’investigation"],
         platform="Linux, Windows, macOS · Python",
         install="python3 -m venv ~/.venvs/volatility3\nsource ~/.venvs/volatility3/bin/activate\npython -m pip install volatility3\nvol --help",
         limits="Nécessite une image mémoire acquise légalement et proprement. Travailler sur copie, avec hash et chaîne de conservation.",
         links=[("Dépôt officiel", "https://github.com/volatilityfoundation/volatility3"), ("Documentation", "https://volatility3.readthedocs.io/")]),
    dict(group="reference", name="Autopsy", version="Forensique disque", category="DFIR", status="Référence recommandée", tone="service",
         summary="Plateforme graphique d’investigation numérique pour images disque, fichiers supprimés, artefacts navigateur, e-mails et timelines.",
         features=["Analyse d’images disque", "Récupération de fichiers", "Timeline d’activité", "Artefacts web et système", "Rapports d’investigation"],
         platform="Windows, Linux, macOS",
         install="# Télécharger l’installateur officiel Autopsy\n# Créer un cas, ajouter une image disque de laboratoire\n# Toujours analyser une copie, jamais l’original",
         limits="Respecter la chaîne de conservation, les hashes et l’autorisation. Les résultats doivent être interprétés par un analyste.",
         links=[("Site officiel", "https://www.autopsy.com/"), ("Documentation", "https://www.sleuthkit.org/autopsy/docs/user-docs/")]),
    dict(group="reference", name="Nuclei", version="Scanner de vulnérabilités", category="Pentest web", status="Référence recommandée", tone="service",
         summary="Scanner rapide basé sur des templates YAML pour vérifier expositions, mauvaises configurations et vulnérabilités connues.",
         features=["Templates communautaires", "Scan web et réseau", "Détection CVE et expositions", "Templates personnalisés", "Sorties JSON et rapports"],
         platform="Linux, Windows, macOS · binaire Go",
         install="# Télécharger le binaire officiel depuis les Releases\nchmod +x ./nuclei\n./nuclei -version\n./nuclei -update-templates",
         limits="Scanner uniquement des cibles autorisées, limiter le débit et valider manuellement chaque finding avant conclusion.",
         links=[("Documentation officielle", "https://docs.projectdiscovery.io/tools/nuclei/overview"), ("Releases", "https://github.com/projectdiscovery/nuclei/releases")]),
    dict(group="reference", name="ffuf", version="Fuzzing web", category="Pentest web", status="Référence recommandée", tone="service",
         summary="Fuzzer web très rapide pour découvrir répertoires, fichiers, paramètres et hôtes virtuels dans un périmètre autorisé.",
         features=["Découverte de chemins", "Fuzzing de paramètres", "Virtual hosts", "Filtres de réponses", "Sorties JSON/HTML"],
         platform="Linux, Windows, macOS · Go",
         install="sudo apt update\nsudo apt install ffuf\nffuf -V",
         limits="Peut générer beaucoup de requêtes. Régler débit et threads, respecter le périmètre et éviter les environnements fragiles.",
         links=[("Dépôt officiel", "https://github.com/ffuf/ffuf")]),
    dict(group="reference", name="BloodHound", version="Chemins d’attaque AD", category="Active Directory", status="Référence recommandée", tone="service",
         summary="Cartographie des relations Active Directory et Azure pour visualiser les chemins d’attaque vers les comptes privilégiés.",
         features=["Graphe d’identités et permissions", "Chemins vers Domain Admin", "Analyse des ACL dangereuses", "Collecteurs SharpHound/AzureHound", "Priorisation des corrections"],
         platform="Docker · navigateur · collecteurs AD/Azure",
         install="# Déployer BloodHound Community Edition avec Docker Compose\n# Suivre le guide officiel, puis collecter uniquement\n# dans un domaine de laboratoire ou autorisé",
         limits="Données d’annuaire très sensibles : protéger la base, limiter l’accès et ne collecter qu’avec autorisation écrite.",
         links=[("Documentation officielle", "https://bloodhound.specterops.io/"), ("Dépôt officiel", "https://github.com/SpecterOps/BloodHound")]),
    dict(group="reference", name="Atomic Red Team", version="Émulation d’attaques", category="Purple team", status="Référence recommandée", tone="service",
         summary="Bibliothèque de tests atomiques cartographiés MITRE ATT&CK pour vérifier si les détections fonctionnent vraiment.",
         features=["Tests par technique ATT&CK", "Validation des alertes", "Exercices purple team", "Tests reproductibles", "Amélioration continue du SOC"],
         platform="Windows, Linux, macOS · laboratoire isolé",
         install="# Installer Invoke-AtomicRedTeam depuis le dépôt officiel\n# Choisir un test ATT&CK, lire son code, puis l’exécuter\n# uniquement dans une VM de laboratoire isolée",
         limits="Certains tests modifient le système ou simulent des actions malveillantes. Snapshot, isolation et autorisation obligatoires.",
         links=[("Dépôt officiel", "https://github.com/redcanaryco/atomic-red-team"), ("Documentation", "https://atomicredteam.io/")]),

    dict(group="reference", name="Lynis", version="Audit Linux", category="Durcissement", status="Référence recommandée", tone="service",
         summary="Audit de sécurité et de conformité Linux, macOS et Unix sans agent : SSH, noyau, services, permissions et durcissement.",
         features=["Audit système sans agent", "Contrôles SSH et noyau", "Permissions et services", "Indice de durcissement", "Conseils de correction"],
         platform="Linux, macOS, Unix · très léger",
         install="sudo apt update\nsudo apt install lynis\nsudo lynis audit system",
         limits="Ne corrige rien automatiquement. Lire chaque avertissement dans son contexte avant de modifier un serveur.",
         links=[("Dépôt officiel", "https://github.com/CISOfy/lynis"), ("Documentation", "https://cisofy.com/lynis/")]),
    dict(group="reference", name="osquery", version="SQL endpoint", category="Visibilité endpoint", status="Référence recommandée", tone="service",
         summary="Interroge un poste ou un serveur comme une base SQL : processus, ports, utilisateurs, logiciels, connexions et persistance.",
         features=["Requêtes SQL système", "Processus et ports ouverts", "Utilisateurs et logiciels", "Détection de persistance", "Packs de requêtes planifiées"],
         platform="Linux, Windows, macOS · léger à moyen",
         install="# Installer le paquet officiel osquery pour ton OS\nosqueryi\nSELECT pid, name, path FROM processes LIMIT 10;",
         limits="Ce n’est pas un EDR. Des requêtes trop fréquentes peuvent charger la machine ; tester les packs avant déploiement.",
         links=[("Dépôt officiel", "https://github.com/osquery/osquery"), ("Documentation", "https://osquery.readthedocs.io/")]),
    dict(group="reference", name="Hayabusa", version="EVTX + Sigma", category="DFIR Windows", status="Référence recommandée", tone="service",
         summary="Analyse rapide des journaux Windows EVTX avec règles Sigma et génération de chronologies d’incident.",
         features=["Analyse EVTX rapide", "Règles Sigma intégrées", "Timeline DFIR", "Sorties CSV/JSON", "Binaire Rust léger"],
         platform="Windows, Linux, macOS · binaire léger",
         install="# Télécharger la release officielle Hayabusa\nhayabusa csv-timeline -d <dossier-evtx> -o timeline.csv",
         limits="La qualité dépend des journaux collectés. Vérifier les conditions de licence avant redistribution ou intégration commerciale.",
         links=[("Dépôt officiel", "https://github.com/Yamato-Security/hayabusa")]),
    dict(group="reference", name="Trivy", version="CVE + SBOM", category="Conteneurs et dépendances", status="Référence recommandée", tone="service",
         summary="Scanner de vulnérabilités pour images Docker, systèmes de fichiers, dépôts, dépendances, IaC, Kubernetes et SBOM.",
         features=["Images et conteneurs", "Dépendances et CVE", "Secrets et mauvaises configurations", "IaC et Kubernetes", "Génération SBOM"],
         platform="Linux, Windows, macOS · CLI",
         install="# Installer Trivy depuis la documentation officielle\ntrivy fs .\ntrivy image <image>:<tag>",
         limits="La base de vulnérabilités demande disque et mises à jour. Trier les CVE selon l’exposition réelle, pas seulement le score.",
         links=[("Dépôt officiel", "https://github.com/aquasecurity/trivy"), ("Documentation", "https://trivy.dev/")]),
    dict(group="reference", name="Semgrep", version="SAST", category="Sécurité du code", status="Référence recommandée", tone="service",
         summary="Analyse statique rapide pour repérer les motifs dangereux dans le code avant publication ou livraison client.",
         features=["Règles de sécurité lisibles", "Nombreux langages", "Analyse locale rapide", "Intégration CI", "Règles personnalisées"],
         platform="Linux, Windows, macOS · Python/CLI",
         install="python3 -m pip install semgrep\nsemgrep scan --config auto .",
         limits="La Community Edition a des limites d’analyse inter-fichiers et les règles communautaires ont leur propre licence. Vérifier les faux positifs.",
         links=[("Dépôt officiel", "https://github.com/semgrep/semgrep"), ("Documentation", "https://semgrep.dev/docs/")]),
    dict(group="reference", name="TruffleHog", version="Secrets", category="Sécurité du code", status="Référence recommandée", tone="service",
         summary="Détecte les secrets oubliés dans Git, les fichiers, les images et les stockages, avec classification des résultats.",
         features=["Scan Git et fichiers", "Détection de clés et tokens", "Classification des secrets", "Vérification optionnelle", "Sorties exploitables en CI"],
         platform="Linux, Windows, macOS · CLI léger",
         install="# Installer la release officielle TruffleHog\ntrufflehog git file://. --no-verification",
         limits="La vérification active contacte les API des fournisseurs. Commencer sans vérification et ne jamais publier un secret trouvé : le révoquer.",
         links=[("Dépôt officiel", "https://github.com/trufflesecurity/trufflehog")]),
    dict(group="reference", name="OWASP Amass", version="Surface d’attaque", category="OSINT défensif", status="Référence recommandée", tone="service",
         summary="Cartographie la surface d’attaque externe : domaines, sous-domaines, actifs et relations entre eux.",
         features=["Énumération de sous-domaines", "Cartographie d’actifs", "Sources OSINT multiples", "Relations DNS et certificats", "Suivi de surface exposée"],
         platform="Linux, Windows, macOS · moyen",
         install="# Installer la release officielle OWASP Amass\namass enum -passive -d exemple.ne",
         limits="Certaines sources demandent des clés API. La reconnaissance active exige une autorisation écrite et peut déclencher des alertes.",
         links=[("Dépôt officiel", "https://github.com/owasp-amass/amass")]),
    dict(group="reference", name="Prowler", version="Cloud posture", category="Cloud", status="Référence recommandée", tone="service",
         summary="Audit de posture et conformité cloud sur AWS, Azure, GCP, Kubernetes et Microsoft 365.",
         features=["Contrôles CIS et NIST", "AWS, Azure et GCP", "Kubernetes et Microsoft 365", "Rapports de conformité", "CLI ou tableau de bord"],
         platform="CLI légère · dashboard serveur plus lourd",
         install="python3 -m pip install prowler\nprowler aws --profile audit-readonly",
         limits="Utiliser uniquement des identifiants cloud en lecture seule. Le dashboard local est plus lourd que la CLI.",
         links=[("Dépôt officiel", "https://github.com/prowler-cloud/prowler"), ("Documentation", "https://docs.prowler.com/")]),
    dict(group="reference", name="Certipy", version="AD CS", category="Active Directory", status="Référence recommandée", tone="service",
         summary="Audit des mauvaises configurations Active Directory Certificate Services et des chemins d’abus ESC.",
         features=["Énumération AD CS", "Détection ESC1 à ESC17", "Analyse des modèles de certificats", "Complément à BloodHound", "Rapports d’audit"],
         platform="Linux/Windows · Python léger",
         install="python3 -m pip install certipy-ad\ncertipy find -u <utilisateur> -p <mot-de-passe> -dc-ip <ip-dc>",
         limits="Outil offensif et défensif : laboratoire ou audit Active Directory explicitement autorisé uniquement.",
         links=[("Dépôt officiel", "https://github.com/ly4k/Certipy")]),
    dict(group="reference", name="Falco", version="Runtime security", category="Conteneurs", status="Référence recommandée", tone="service",
         summary="Détection runtime Linux, conteneurs et Kubernetes via événements noyau et eBPF.",
         features=["Shell dans un conteneur", "Montages sensibles", "Processus anormaux", "Règles de détection", "Alertes temps réel"],
         platform="Serveur Linux/Kubernetes · privilèges requis",
         install="# Déployer Falco selon la documentation officielle\n# Tester d’abord sur un serveur de laboratoire",
         limits="Demande compatibilité noyau/eBPF, privilèges et réglage des règles pour limiter bruit et charge CPU. Pas un outil de poste quotidien.",
         links=[("Dépôt officiel", "https://github.com/falcosecurity/falco"), ("Documentation", "https://falco.org/docs/")]),
    dict(group="reference", name="DFIR-IRIS", version="Case management", category="Réponse à incident", status="Référence recommandée", tone="service",
         summary="Gestion collaborative des cas d’incident : chronologie, IOC, preuves, tâches et rapports.",
         features=["Dossiers d’incident", "Chronologie partagée", "IOC et preuves", "Tâches d’investigation", "Rapports collaboratifs"],
         platform="Serveur Docker · réseau privé",
         install="# Déployer DFIR-IRIS avec Docker Compose officiel\n# Héberger sur serveur privé avec sauvegardes",
         limits="Trop lourd pour un PC de 3,6 Go RAM en usage confortable. Sauvegardes, accès privé et vérification de version obligatoires.",
         links=[("Dépôt officiel", "https://github.com/dfir-iris/iris-web")]),
    dict(group="reference", name="Apache CALDERA", version="Purple team", category="Émulation d’adversaire", status="Référence recommandée", tone="service",
         summary="Émulation d’adversaire et exercices purple team scénarisés, cartographiés MITRE ATT&CK.",
         features=["Opérations scénarisées", "Techniques MITRE ATT&CK", "Validation des détections", "Exercices purple team", "Rapports d’opération"],
         platform="Laboratoire isolé · 8 Go RAM recommandés",
         install="# Installer Apache CALDERA dans une VM de laboratoire isolée\n# Ne jamais exposer le serveur sur Internet",
         limits="Trop lourd pour le PC actuel et sensible : laboratoire isolé uniquement, jamais sur un réseau client sans cadre écrit très strict.",
         links=[("Dépôt officiel", "https://github.com/apache/caldera")]),
]

NAV = """
<header class="site-header">
  <a class="brand" href="{root}index.html" aria-label="NACF — accueil">
    <img src="{root}assets/nacf-emblem.webp" alt="" width="46" height="46">
    <span><strong>NACF</strong><small>Niger Anonymous Cyber Force</small></span>
  </a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>
  <nav id="main-nav" class="main-nav" aria-label="Navigation principale">
    <a href="{root}index.html">Accueil</a>
    <a href="{root}tools/index.html">Outils</a>
    <a href="{root}index.html#projets">Projets</a>
    <a href="{root}index.html#services">Services</a>
    <a href="{root}index.html#apropos">À propos</a>
    <a href="{root}legal.html">Cadre légal</a>
    <a class="nav-cta" href="https://github.com/Life-Is-Nothing" target="_blank" rel="noopener">GitHub</a>
  </nav>
</header>
"""

FOOTER = """
<footer class="site-footer">
  <div>
    <strong>NACF — Niger Anonymous Cyber Force</strong>
    <p>Protéger. Détecter. Répondre.</p>
  </div>
  <nav aria-label="Liens de pied de page">
    <a href="{root}tools/index.html">Arsenal</a>
    <a href="{root}legal.html">Cadre légal</a>
    <a href="https://github.com/Life-Is-Nothing/NACF" target="_blank" rel="noopener">Dépôt NACF</a>
    <a href="https://t.me/LifIsNothing" target="_blank" rel="noopener">Telegram</a>
  </nav>
  <p class="copyright">© <span data-year></span> NACF · Life-Is-Nothing · Niamey, Niger</p>
</footer>
"""

def page(title, description, root, body, extra_class=""):
    return f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#050807">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://life-is-nothing.github.io/NACF/">
  <meta property="og:image" content="https://life-is-nothing.github.io/NACF/assets/og-nacf.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(title)}">
  <meta name="twitter:description" content="{escape(description)}">
  <meta name="twitter:image" content="https://life-is-nothing.github.io/NACF/assets/og-nacf.jpg">
  <link rel="canonical" href="https://life-is-nothing.github.io/NACF/">
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"NACF — Niger Anonymous Cyber Force","url":"https://life-is-nothing.github.io/NACF/","logo":"https://life-is-nothing.github.io/NACF/assets/nacf-emblem.webp","sameAs":["https://github.com/Life-Is-Nothing","https://t.me/LifIsNothing"]}}</script>
  <link rel="icon" href="{root}assets/nacf-emblem.webp">
  <link rel="stylesheet" href="{root}assets/style.css">
  <script src="{root}assets/app.js" defer></script>
</head>
<body class="{extra_class}">
  <div class="scroll-progress" aria-hidden="true"></div>
  <div class="ambient ambient-one" aria-hidden="true"></div>
  <div class="ambient ambient-two" aria-hidden="true"></div>
  <div class="cursor-glow" aria-hidden="true"></div>
  <a class="skip-link" href="#contenu">Aller au contenu</a>
  {NAV.format(root=root)}
  <main id="contenu">
{body}
  </main>
  {FOOTER.format(root=root)}
  <button class="back-top" type="button" aria-label="Retour en haut">↑</button>
</body>
</html>
"""

def tool_card(tool, detailed=False):
    features = "".join(f"<li>{escape(item)}</li>" for item in tool["features"])
    links = "".join(
        f'<a class="button {"button-primary" if i == 0 else "button-ghost"}" href="{escape(url)}" target="_blank" rel="noopener">{escape(label)}</a>'
        for i, (label, url) in enumerate(tool["links"])
    )
    search_text = " ".join([tool["name"], tool["category"], tool["summary"], " ".join(tool["features"])]).lower()
    detail = ""
    if detailed:
        detail = f"""
        <div class="tool-detail">
          <div>
            <h4>Fonctionnalités</h4>
            <ul class="feature-list">{features}</ul>
          </div>
          <div>
            <h4>Plateforme</h4>
            <p>{escape(tool['platform'])}</p>
            <h4>Installation / lancement</h4>
            <div class="code-block">
              <button class="copy-button" type="button">Copier</button>
              <pre><code>{escape(tool['install'])}</code></pre>
            </div>
            <h4>Limites et cadre</h4>
            <p class="limit">{escape(tool['limits'])}</p>
            <div class="tool-links">{links}</div>
          </div>
        </div>"""
    else:
        detail = f'<ul class="feature-list compact">{features}</ul><a class="text-link" href="tools/index.html#{slug(tool["name"])}">Voir fonctions et installation →</a>'
    return f"""
    <article class="tool-card reveal" id="{slug(tool['name'])}" data-group="{tool['group']}" data-search="{escape(search_text)}">
      <div class="tool-monogram" aria-hidden="true">{escape(''.join(word[0] for word in tool['name'].replace('-', ' ').split()[:2]).upper())}</div>
      <div class="tool-top">
        <span class="category">{escape(tool['category'])}</span>
        <span class="status status-{tool['tone']}">{escape(tool['status'])}</span>
      </div>
      <h3>{escape(tool['name'])} <small>{escape(tool['version'])}</small></h3>
      <p>{escape(tool['summary'])}</p>
      {detail}
    </article>"""

def slug(name):
    return "".join(ch.lower() if ch.isalnum() else "-" for ch in name).strip("-").replace("--", "-")

def home():
    featured_names = ["ANON227 Pro", "HARMATTAN", "SAHEL SOC", "SAHEL SPIDER", "CyberSens", "SAHEL MOON"]
    featured = "".join(tool_card(next(t for t in TOOLS if t["name"] == name)) for name in featured_names)
    arsenal = "".join(
        f'<a class="arsenal-chip reveal" href="tools/index.html#{slug(t["name"])}"><strong>{escape(t["name"])}</strong><span>{escape(t["category"])}</span></a>'
        for t in TOOLS if t["group"] in ("arsenal", "reference")
    )
    marquee_names = ["ANON227", "HARMATTAN", "SAHEL SOC", "Burp Suite", "Nmap", "Wireshark", "Velociraptor", "Wazuh", "Zeek", "Suricata", "Sigma", "YARA", "Nuclei", "BloodHound"]
    marquee = "".join(f"<span>{escape(name)}</span>" for name in marquee_names * 2)
    body = f"""
    <section class="hero">
      <div class="hero-copy">
        <p class="eyebrow">// NIGER · CYBERSÉCURITÉ · AFRIQUE FRANCOPHONE</p>
        <h1>NACF<br><span>Niger Anonymous<br>Cyber Force</span></h1>
        <p class="hero-lead">Des outils de cybersécurité légers, concrets et adaptés aux réalités du Niger et de l’Afrique de l’Ouest : audit réseau, détection, confidentialité, OSINT défensif et sensibilisation.</p>
        <div class="hero-actions">
          <a class="button button-primary" href="tools/index.html">Explorer l’arsenal</a>
          <a class="button button-ghost" href="https://github.com/Life-Is-Nothing/ANON227/releases/tag/v1.3.8" target="_blank" rel="noopener">Télécharger ANON227</a>
        </div>
        <ul class="hero-points">
          <li>Usage autorisé uniquement</li>
          <li>Conçu pour machines légères</li>
          <li>Conçu au Niger</li>
        </ul>
        <div class="terminal-card" aria-label="Terminal NACF">
          <div class="terminal-bar"><span></span><span></span><span></span><strong>nacf@niamey: ~/arsenal</strong></div>
          <p><span class="prompt">$</span> <span class="typed" data-typed="protéger · détecter · répondre"></span><span class="caret"></span></p>
          <p class="terminal-ok">[OK] 45 fiches outils · cadre autorisé</p>
        </div>
      </div>
      <div class="hero-emblem">
        <div class="orbit orbit-one" aria-hidden="true"></div>
        <div class="orbit orbit-two" aria-hidden="true"></div>
        <span class="float-chip chip-one">SOC</span>
        <span class="float-chip chip-two">DFIR</span>
        <span class="float-chip chip-three">OSINT</span>
        <img src="assets/nacf-emblem.webp" alt="Emblème Niger Anonymous Cyber Force" width="900" height="900">
        <p>PROTÉGER · DÉTECTER · RÉPONDRE</p>
      </div>
    </section>

    <div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee}</div></div>

    <section class="stats" aria-label="Chiffres du portfolio">
      <div><strong data-count="9">0</strong><span>projets NACF</span></div>
      <div><strong data-count="45">0</strong><span>fiches outils détaillées</span></div>
      <div><strong data-count="12">0</strong><span>références professionnelles</span></div>
      <div><strong data-count="1">0</strong><span>téléchargement public</span></div>
    </section>

    <section class="section warning">
      <div class="warning-icon" aria-hidden="true">!</div>
      <div>
        <h2>Éducation, recherche et tests autorisés uniquement</h2>
        <p>Les outils présentés ici servent à protéger, auditer et apprendre. Ne les utilise jamais contre un système, un réseau, un domaine ou une personne sans autorisation écrite explicite. Un résultat d’outil n’est pas une preuve : il doit être vérifié.</p>
      </div>
    </section>

    <section class="section" id="projets">
      <div class="section-heading">
        <p class="eyebrow">// PROJETS NACF</p>
        <h2>Construire des défenses adaptées au terrain</h2>
        <p>Chaque projet répond à un besoin concret : voir le réseau, détecter les attaques, protéger la vie privée, sensibiliser les utilisateurs et produire des rapports exploitables.</p>
      </div>
      <div class="tool-grid">{featured}</div>
      <p class="section-action"><a class="button button-ghost" href="tools/index.html">Voir les 45 outils détaillés</a></p>
    </section>


    <section class="section gallery-section" id="captures">
      <div class="section-heading">
        <p class="eyebrow">// INTERFACES DES PROJETS</p>
        <h2>Voir les outils, pas seulement les promesses</h2>
        <p>Captures d’interface des projets NACF. Quand des données client ou sensibles ne doivent pas être publiées, la capture est explicitement étiquetée démonstration ou test.</p>
      </div>
      <div class="gallery-grid">
        <figure class="shot-card reveal"><a href="assets/screenshots/anon227.webp"><img src="assets/screenshots/anon227.webp" alt="Interface ANON227 avec globe du circuit Tor" loading="lazy"></a><figcaption><strong>ANON227 Pro</strong><span>Aperçu d’interface v1.3 · données d’exemple</span></figcaption></figure>
        <figure class="shot-card reveal"><a href="assets/screenshots/harmattan.webp"><img src="assets/screenshots/harmattan.webp" alt="Sommaire du rapport Harmattan" loading="lazy"></a><figcaption><strong>HARMATTAN</strong><span>Rapport d’audit · capture de démonstration</span></figcaption></figure>
        <figure class="shot-card reveal"><a href="assets/screenshots/sahel-soc.webp"><img src="assets/screenshots/sahel-soc.webp" alt="Tableau de bord SAHEL SOC" loading="lazy"></a><figcaption><strong>SAHEL SOC</strong><span>Supervision défensive · données de test</span></figcaption></figure>
        <figure class="shot-card reveal"><a href="assets/screenshots/sahel-spider.webp"><img src="assets/screenshots/sahel-spider.webp" alt="Tableau de bord SAHEL SPIDER" loading="lazy"></a><figcaption><strong>SAHEL SPIDER</strong><span>Reconnaissance autorisée · démonstration étiquetée</span></figcaption></figure>
        <figure class="shot-card reveal"><a href="assets/screenshots/sahel-moon.webp"><img src="assets/screenshots/sahel-moon.webp" alt="Tableau de bord SAHEL MOON" loading="lazy"></a><figcaption><strong>SAHEL MOON</strong><span>Audit web par agents · démonstration étiquetée</span></figcaption></figure>
        <figure class="shot-card reveal"><a href="assets/screenshots/netmap.webp"><img src="assets/screenshots/netmap.webp" alt="Topologie réseau réelle dans Netmap" loading="lazy"></a><figcaption><strong>Netmap</strong><span>Capture réelle du réseau local · 13 décembre 2026</span></figcaption></figure>
      </div>
    </section>

    <section class="section services-section" id="services">
      <div class="section-heading">
        <p class="eyebrow">// SERVICES NACF</p>
        <h2>Protéger les organisations du terrain</h2>
        <p>Interventions cadrées, autorisation écrite, périmètre défini et rapport exploitable. Aucun test sur un système tiers sans accord du propriétaire.</p>
      </div>
      <div class="services-grid">
        <article class="service-card reveal"><span>01</span><h3>Audit réseau autorisé</h3><p>Cartographie du réseau local, services exposés, risques prioritaires et plan de correction adapté aux petites machines.</p></article>
        <article class="service-card reveal"><span>02</span><h3>Sensibilisation PME &amp; ONG</h3><p>Phishing, mots de passe, Mobile Money, sauvegarde et réflexes d’incident, en français simple et exemples locaux.</p></article>
        <article class="service-card reveal"><span>03</span><h3>Formation cybersécurité</h3><p>Termux, Linux, réseau, OSINT défensif et bases du SOC pour étudiants et équipes techniques.</p></article>
        <article class="service-card reveal"><span>04</span><h3>Durcissement &amp; détection</h3><p>SSH, pare-feu, Fail2Ban, honeypot, journalisation et première supervision défensive légère.</p></article>
      </div>
      <div class="contact-panel reveal">
        <div><h3>Un audit, une formation ou une démonstration ?</h3><p>Écris le besoin, le périmètre et la ville. Réponse avec les prochaines étapes et les limites honnêtes.</p></div>
        <div class="hero-actions"><a class="button button-primary" href="https://t.me/LifIsNothing" target="_blank" rel="noopener">Contacter sur Telegram</a><a class="button button-ghost" href="https://github.com/Life-Is-Nothing" target="_blank" rel="noopener">Voir GitHub</a></div>
      </div>
    </section>

    <section class="section arsenal-section">
      <div class="section-heading">
        <p class="eyebrow">// ARSENAL + RÉFÉRENCES PRO</p>
        <h2>Les meilleurs outils, sans les présenter faussement comme maîtrisés</h2>
        <p>Arsenal réellement utilisé, plus une sélection professionnelle de référence : Velociraptor, Wazuh, Zeek, Suricata, Sigma, YARA, Volatility, Autopsy, Nuclei, ffuf, BloodHound, Atomic Red Team, Lynis, osquery, Hayabusa, Trivy, Semgrep, TruffleHog, Amass, Prowler, Certipy, Falco, DFIR-IRIS et CALDERA.</p>
      </div>
      <div class="arsenal-grid">{arsenal}</div>
    </section>

    <section class="section about" id="apropos">
      <div>
        <p class="eyebrow">// À PROPOS</p>
        <h2>Life-Is-Nothing</h2>
        <p><strong>Mohamed Adoungouss Ibrahim</strong> — Responsable Sécurité Offensive &amp; Audit à l’ASN, titulaire d’un DUT Cybersécurité de l’IUT de Dosso et étudiant en Licence 3 Cybersécurité.</p>
        <p>Objectif : devenir une référence cybersécurité au Niger et au-delà, en construisant des outils utiles aux PME, ONG, étudiants et équipes techniques d’Afrique francophone.</p>
        <div class="hero-actions">
          <a class="button button-primary" href="https://github.com/Life-Is-Nothing" target="_blank" rel="noopener">GitHub</a>
          <a class="button button-ghost" href="https://t.me/LifIsNothing" target="_blank" rel="noopener">Telegram</a>
        </div>
      </div>
      <div class="principles">
        <article><strong>01 · Terrain</strong><p>Des outils pensés pour les contraintes réelles : petites machines, connexion limitée, Mobile Money, PME et ONG.</p></article>
        <article><strong>02 · Preuve</strong><p>Des résultats vérifiables, des rapports clairs et aucune promesse magique.</p></article>
        <article><strong>03 · Éthique</strong><p>Autorisation écrite, périmètre défini et protection des données avant toute action.</p></article>
      </div>
    </section>
    """
    return page("NACF — Niger Anonymous Cyber Force | Portfolio cybersécurité",
                "Portfolio NACF : outils de cybersécurité créés et utilisés par Life-Is-Nothing, fonctionnalités, installation et cadre d’usage autorisé.",
                "", body, "home-page")

def tools_page():
    groups = [
        ("nacf", "Outils créés par NACF", "Projets conçus pour l’audit, la détection, la confidentialité et la sensibilisation. Seul ANON227 est actuellement téléchargeable publiquement ; les autres sont présentés honnêtement selon leur état."),
        ("arsenal", "Arsenal utilisé", "Outils tiers réellement utilisés dans le travail quotidien, le laboratoire et le durcissement."),
        ("reference", "Références professionnelles recommandées", "Les meilleurs outils open source à connaître et à maîtriser progressivement. Ils sont recommandés par NACF, sans être faussement présentés comme outils du quotidien."),
        ("evaluation", "Veille et évaluation", "Outils en essai ou étudiés. Ils ne sont pas présentés comme maîtrisés ni utilisés en mission."),
    ]
    sections = ""
    for group, title, intro in groups:
        cards = "".join(tool_card(t, detailed=True) for t in TOOLS if t["group"] == group)
        sections += f"""
        <section class="section tool-section" data-section="{group}">
          <div class="section-heading">
            <p class="eyebrow">// {escape(title.upper())}</p>
            <h2>{escape(title)}</h2>
            <p>{escape(intro)}</p>
          </div>
          <div class="tool-list">{cards}</div>
        </section>"""
    body = f"""
    <section class="page-hero">
      <p class="eyebrow">// ARSENAL NACF</p>
      <h1>Outils, fonctionnalités<br>et installation</h1>
      <p>45 outils détaillés : 9 créations NACF, 9 outils actifs utilisés, 24 références professionnelles recommandées et 3 outils en évaluation. Chaque fiche indique ce que l’outil fait, comment l’installer ou le lancer, et ce qu’il ne faut pas en attendre.</p>
      <div class="tool-toolbar">
        <label class="search-box">
          <span>Rechercher un outil</span>
          <input id="tool-search" type="search" placeholder="Ex. Tor, réseau, OSINT, SOC…" autocomplete="off">
        </label>
        <div class="filter-row" role="group" aria-label="Filtrer les outils">
          <button type="button" class="filter active" data-filter="all">Tous</button>
          <button type="button" class="filter" data-filter="nacf">Créations NACF</button>
          <button type="button" class="filter" data-filter="arsenal">Arsenal utilisé</button>
          <button type="button" class="filter" data-filter="reference">Références pro</button>
          <button type="button" class="filter" data-filter="evaluation">Évaluation</button>
        </div>
        <p id="tool-count" class="tool-count" aria-live="polite"></p>
      </div>
    </section>
    <section class="section warning compact-warning">
      <div class="warning-icon" aria-hidden="true">!</div>
      <div>
        <h2>Autorisation écrite obligatoire</h2>
        <p>Scanners, proxies, honeypots et outils OSINT doivent rester dans un laboratoire, sur tes propres systèmes ou dans un périmètre écrit autorisé.</p>
      </div>
    </section>
    {sections}
    <p id="no-results" class="no-results" hidden>Aucun outil ne correspond à cette recherche.</p>
    """
    return page("Outils NACF — fonctionnalités et installation",
                "Arsenal NACF détaillé : créations, outils utilisés, fonctionnalités, plateformes, installation et limites.",
                "../", body, "tools-page")

def legal_page():
    body = """
    <section class="page-hero narrow">
      <p class="eyebrow">// CADRE LÉGAL ET ÉTHIQUE</p>
      <h1>Utiliser les outils<br>avec autorisation</h1>
      <p>Ce portfolio présente des outils de cybersécurité à but éducatif, défensif et professionnel. Il ne donne aucune autorisation d’attaquer un système tiers.</p>
    </section>
    <section class="section legal-grid">
      <article><h2>1. Autorisation écrite</h2><p>Avant tout scan, test, capture ou investigation, obtiens une autorisation écrite précisant le propriétaire, le périmètre, les dates, les méthodes permises et les contacts d’urgence.</p></article>
      <article><h2>2. Données personnelles</h2><p>Ne collecte que les données nécessaires. Protège les captures, journaux et rapports. Ne publie jamais mots de passe, clés API, adresses privées, journaux bruts ou données client.</p></article>
      <article><h2>3. Résultats à vérifier</h2><p>Un scanner, un agent IA ou un moteur OSINT peut produire des faux positifs. Chaque conclusion importante doit être reproduite et confirmée manuellement.</p></article>
      <article><h2>4. Outils tiers</h2><p>Les outils tiers appartiennent à leurs auteurs et restent soumis à leurs licences et conditions. Les liens officiels sont fournis pour installation et documentation.</p></article>
      <article><h2>5. Projets NACF</h2><p>Sauf mention contraire, les projets NACF présentés sans lien de téléchargement sont des prototypes, outils internes ou services en développement. Leur présentation ne vaut pas mise à disposition publique.</p></article>
      <article><h2>6. Contact</h2><p>Pour une démonstration, une formation ou un audit autorisé, contacte NACF via <a href="https://github.com/Life-Is-Nothing" target="_blank" rel="noopener">GitHub</a> ou <a href="https://t.me/LifIsNothing" target="_blank" rel="noopener">Telegram</a>.</p></article>
    </section>
    """
    return page("Cadre légal — NACF", "Cadre légal et éthique d’utilisation des outils présentés par NACF.", "", body, "legal-page")

def not_found():
    body = """
    <section class="page-hero narrow center">
      <img class="not-found-emblem" src="assets/nacf-emblem.webp" alt="">
      <p class="eyebrow">// ERREUR 404</p>
      <h1>Page introuvable</h1>
      <p>Cette page n’existe pas ou a été déplacée.</p>
      <p><a class="button button-primary" href="index.html">Retour à l’accueil</a></p>
    </section>
    """
    return page("Page introuvable — NACF", "Page introuvable sur le portfolio NACF.", "", body)

def readme():
    return """<p align="center"><img src="assets/nacf-banner.jpg" alt="NACF — Niger Anonymous Cyber Force" width="100%"></p>

<h1 align="center">NACF — Niger Anonymous Cyber Force</h1>

<p align="center"><strong>Protéger · Détecter · Répondre</strong></p>

<p align="center">
  <a href="https://life-is-nothing.github.io/NACF/"><img alt="Site NACF" src="https://img.shields.io/badge/Site-NACF-ff7a1a?style=for-the-badge"></a>
  <a href="https://life-is-nothing.github.io/NACF/tools/"><img alt="45 outils" src="https://img.shields.io/badge/Outils-45_fiches-16a34a?style=for-the-badge"></a>
  <a href="https://github.com/Life-Is-Nothing/ANON227/releases/tag/v1.3.8"><img alt="ANON227" src="https://img.shields.io/badge/ANON227-v1.3.8-7c3aed?style=for-the-badge"></a>
  <img alt="Français" src="https://img.shields.io/badge/Langue-Fran%C3%A7ais-0ea5e9?style=for-the-badge">
</p>

Portfolio cybersécurité de **Life-Is-Nothing** : outils créés au Niger, arsenal
utilisé, références professionnelles, fonctionnalités, installation et cadre
d’usage autorisé.

## Accès rapide

- **Site :** https://life-is-nothing.github.io/NACF/
- **Arsenal :** https://life-is-nothing.github.io/NACF/tools/
- **Cadre légal :** https://life-is-nothing.github.io/NACF/legal.html
- **ANON227 :** https://github.com/Life-Is-Nothing/ANON227
- **Telegram :** https://t.me/LifIsNothing

## Contenu

- **9 projets NACF** — ANON227, Harmattan, KHAMSIN, SAHEL SENTINEL, SAHEL SOC,
  SAHEL SPIDER, SAHEL MOON, CyberSens et Netmap.
- **9 outils actifs utilisés** — Burp Suite, Nmap, Wireshark, Tor, Cowrie, UFW,
  Fail2Ban, OpenCode et Agentic Bug Hunter.
- **24 références professionnelles** — Velociraptor, Wazuh, Zeek, Suricata,
  Sigma, YARA, Volatility 3, Autopsy, Nuclei, ffuf, BloodHound, Atomic Red Team,
  Lynis, osquery, Hayabusa, Trivy, Semgrep, TruffleHog, OWASP Amass, Prowler,
  Certipy, Falco, DFIR-IRIS et Apache CALDERA.
- **3 outils en évaluation** — présentés honnêtement comme veille, pas comme maîtrise.

## Interfaces

| ANON227 | SAHEL SOC | Netmap |
|---|---|---|
| ![ANON227](assets/screenshots/anon227.webp) | ![SAHEL SOC](assets/screenshots/sahel-soc.webp) | ![Netmap](assets/screenshots/netmap.webp) |

Les captures contenant des données de démonstration ou de test sont étiquetées
comme telles sur le site. Aucune donnée client sensible n’est publiée.

## Services

- Audit réseau local explicitement autorisé
- Sensibilisation cybersécurité PME et ONG
- Formation Termux, Linux, réseau et OSINT défensif
- Durcissement SSH, pare-feu, honeypot et détection légère

## Générer le site

```bash
python3 build.py
```

## Cadre d’utilisation

Éducation, recherche, défense et tests explicitement autorisés uniquement.
Ne jamais utiliser ces outils contre un système, un réseau, un domaine ou une
personne sans autorisation écrite.
"""

SITEMAP = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://life-is-nothing.github.io/NACF/</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>
  <url><loc>https://life-is-nothing.github.io/NACF/tools/</loc><changefreq>weekly</changefreq><priority>0.9</priority></url>
  <url><loc>https://life-is-nothing.github.io/NACF/legal.html</loc><changefreq>monthly</changefreq><priority>0.5</priority></url>
</urlset>
"""

def main():
    (ROOT / "tools").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(home(), encoding="utf-8")
    (ROOT / "tools" / "index.html").write_text(tools_page(), encoding="utf-8")
    (ROOT / "legal.html").write_text(legal_page(), encoding="utf-8")
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    (ROOT / "README.md").write_text(readme(), encoding="utf-8")
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://life-is-nothing.github.io/NACF/sitemap.xml\n", encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(SITEMAP, encoding="utf-8")
    print(f"Generated NACF portfolio with {len(TOOLS)} tools in {ROOT}")

if __name__ == "__main__":
    main()
