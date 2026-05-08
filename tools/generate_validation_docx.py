from __future__ import annotations

import html
import os
import zipfile
from datetime import datetime
from pathlib import Path


OUTPUT = Path(r"C:\githubRepos\mini-projet-spring\GUIDE_VALIDATION_PROJET_GESTION_GAMES.docx")


COURSE_SECTIONS = [
    "Quel IDE utiliser ?",
    "Installation de xampp",
    "Installation de POSTMAN",
    "Presentation de l'Atelier 01 : Les couches Modele, Persistance et Service",
    "Creation d'un premier projet Spring boot",
    "Creation de l'entite Produit et de son interface Repository",
    "Configuration du fichier application.properties",
    "Tester l'ajout d'un nouveau Produit",
    "Tester les autres operations CRUD sur l'entite Produit",
    "Creation de la couche Service",
    "L'injection des dependances par le Constructeur",
    "Presentation de l'atelier 02 Spring Boot : Persister et interroger les donnees",
    "Creer une association OneToMany entre deux entites",
    "Interroger les entites en fournissant un attribut non cle",
    "Utilisation de Lombok",
    "Ecrire des requetes @Query en utilisant le langage JPQL",
    "Ecrire des requetes @Query en passant des entites en parametre",
    "Interroger les produits selon l'id de leur categorie",
    "Trier les donnees",
    "Ajouter les methodes du Repository a la couche Service",
    "Presentation de l'atelier 03 Spring Boot : Developper des api/Web services REST",
    "Creer le Web service REST permettant de retourner tous les produits",
    "L'injection des dependances avec Lombok",
    "Creer le Web service REST permettant de consulter un produit",
    "Creer le Web service REST permettant de creer un produit",
    "Creer le Web service REST permettant de modifier un produit",
    "Creer le Web service REST permettant de supprimer un produit",
    "Creer le Web service retournant les produits ayant une certaine categorie",
    "Utiliser Spring Data REST @RepositoryRestResource (Partie 1/2)",
    "Utiliser Spring Data REST @RepositoryRestResource (Partie 2/2)",
    "Retourner l'ID avec Spring Data REST",
    "Restreindre les donnees avec les Projections",
    "Introduction Generale a Angular",
    "Installation de Angular",
    "Creation d'un permier projet Angular",
    "Editer un projet Angular",
    "Empecher Powershell de bloquer execution des scripts ng",
    "Introduction au Data Binding",
    "Note sur la version 20",
    "String Interpolation",
    "Property Binding",
    "Event Binding",
    "Two Way Binding",
    "Introduction aux concepts Standalone et Nostandalone",
    "Creation d'un projet No standalone",
    "Presentation de l'atelier 01 Angular : Creation d'un premier projet",
    "Creation d'un premier projet Angular",
    "Installation de Bootstrap",
    "Creation d'un menu Navbar",
    "Creation du Web Component Produits",
    "Creation du Web Component add-produit",
    "Ajout d'un composant web par defaut",
    "Utiliser le Data Binding pour afficher la liste des produits",
    "Utiliser l'instruction @for",
    "Presentation de l'atelier Creation de formulaire d'ajout des produits",
    "Creation de la classe Modele Produit",
    "Options de l'instruction @for",
    "Creation d'un formulaire pour ajouter un nouveau produit",
    "Creation du Service produit",
    "Interface Vs Classe",
    "Presentation de l'atelier Modification et Suppression des produits",
    "Ajouter un lien pour supprimer un produit",
    "Ajouter un formulaire pour modifier un produit",
    "Transmettre des parametres avec ActivatedRoute",
    "Naviguer entre les pages avec Router",
    "Cacher le champ Id Produit ou le rendre Read Only",
    "Presentation de l'atelier : Ajout de Categorie au Produit",
    "Ajouter la classe Categorie",
    "Ajouter le champ categorie au formulaire d'ajout",
    "Ajouter le champ categorie a la liste des produits",
    "Ajouter le champ categorie au formulaire de modification",
    "Presentation de l'atelier : Consommer des api REST a l'aide de HttpClient",
    "Ajouter le provider PtovideHttpClient",
    "Utiliser HttpClient pour appeler l'api REST qui retourner tous les produits",
    "Utiliser HttpClient pour appeler l'api REST qui ajoute un nouveau produit",
    "Utiliser HttpClient pour appeler l'api REST qui supprime un produit",
    "Utiliser HttpClient pour appeler l'api REST qui modifie un produit",
    "Utiliser HttpClient pour appeler l'api REST concernant les categories",
    "Modifier la categorie d'un produit",
    "Utiliser une constante pour enregistrer l'url des api",
    "Utiliser les variables environnement",
    "Presentation de l'atelier : Consommer des api Spring DATA REST",
    "Creer les api Spring Data Rest, concernant les categories",
    "Creer la classe CategoriesWrapped",
    "Modifier la methode listeCategories et ses appels",
    "Presentation de l'atelier : La recherche dans Angular",
    "Rechercher les produits par categorie",
    "Rechercher par nom des produits en utilisant une api",
    "Rechercher par nom des produits en utilisant l'event keyup",
    "Rechercher par nom des produits en utilisant un pipe",
    "Presentation de l'atelier Transmettre les donnees entre composants",
    "Creer un composant pour lister toutes les categories",
    "Creer un composant pour ajouter et modifier une categorie",
    "Transmettre une categorie d'un composant a l'autre",
    "Ajouter une categorie a l'aide de @Output() et EventEmitter",
    "Modifier une categorie a l'aide de @Output() et EventEmitter",
    "Presentation de l'atelier : L'authentification et les droits d'acces",
    "Creer une page de login",
    "Creation du Service Auth",
    "Contextualisation du menu",
    "Creation d'un guard",
    "Utilisation de LocalStorage",
    "Principe de fonctionnement du token JWT",
    "Spring Security et l'authentification JWT",
    "Presentation de l'atelier : Spring Boot : Generation du JWT Token",
    "Creer le projet et ajouter les dependances",
    "Editer le fichier application.properties",
    "Creer les entites User et Role et leurs interfaces Repository",
    "Ajouter Spring Security et auth0 au projet",
    "Creer la couche service",
    "Creer la classe SecurityConfig",
    "Creer la classe MyUserDetailsService",
    "Generer le token JWT suite a une authentication",
    "Tester la generation du JWT avec POSTMAN",
    "Spring security et la verification authenticite JWT",
    "Presentation de l'atelier : Verification de l'authenticite du Token JWT",
    "Creer le filtre JWTAuthorizationFilter",
    "Ajouter le filtre JWTAuthorizationFilter a la classe SecurityConfig",
    "Restreindre l'acces a une api selon les roles",
    "Presentation de l'atelier : Securiser les api REST par l'authentification JWT",
    "Ajouter les dependances Spring security et JWT",
    "Creer la classe JWTAuthorizationFilter",
    "Creer la classe SecurityConfig",
    "Utiliser la methode requestMatchers() pour restreindre l'acces aux api",
    "Tester avec POSTMAN la securite des api",
    "Eviter les erreurs Cross-Origin",
    "Utiliser Method Security pour restreindre l'acces aux api",
    "Presentation de l'atelier : Consommation avec Angular des api securises JWT",
    "Recuperer le token JWT a la suite d'un login",
    "Inclure le token JWT dans l'appel de l'api /api/all",
    "Afficher la page login seulement lorsque l'utilisateur n'est pas connecte",
    "Ajouter l'authentification JWT aux autres operations CRUD",
    "Presentation de l'atelier Creer un Token Interceptor",
    "Creer l'intercepteur token-interceptor",
    "Modifier le provider provideHttpClient",
    "Definir la fonction intercept",
    "Modifier le service Produit",
    "Presentation de l'atelier : Inscription des Utilisateurs",
    "Creer un formulaire Angular pour l'inscription",
    "Developper l'api /register cote Spring Boot",
    "Consommer l'api /register a partir de Angular",
    "Generer un code secret pour valider l'email",
    "Envoyer par email le code genere",
    "Creer l'api verifEmail pour valider l'email de l'utilisateur",
    "Consommer l'api verifEmail a partir de Angular",
    "Modifier le login pour verifier si l'utilisateur est active",
    "Quelques ameliorations",
    "Presentation de l'atelier Gestion des images",
    "Ajouter, cote Spring Boot, l'attribut image",
    "Creer la classe ImageRestController et tester l'upload",
    "Modifer cote Angular le composant addProduit pour upload une image",
    "Modifer cote Angular le composant updateProduit pour consulter l'image",
    "Modifier cote Angular le composant updateProduit pour modifier l'image",
    "Gerer plusieurs images par produit",
    "Gerer plusieurs images par produit Modification Angular",
    "Stocker les images dans un dossier",
]


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def paragraph(text: str = "", style: str | None = None) -> str:
    if text is None:
        text = ""
    props = ""
    if style:
        props = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>'
    runs = []
    lines = str(text).split("\n")
    for idx, line in enumerate(lines):
        if idx:
            runs.append("<w:r><w:br/></w:r>")
        runs.append(f"<w:r><w:t xml:space=\"preserve\">{esc(line)}</w:t></w:r>")
    return f"<w:p>{props}{''.join(runs)}</w:p>"


def bullet(text: str) -> str:
    return paragraph("• " + text)


def code(text: str) -> str:
    return paragraph(text, "Code")


def heading(text: str, level: int = 1) -> str:
    return paragraph(text, f"Heading{level}")


def section_note(num: int, title: str) -> str:
    lower = title.lower()
    project_term = "Game" if "produit" in lower or "produits" in lower else "element"
    if num <= 3:
        return "Environnement: developper avec VS Code ou Eclipse/STS; XAMPP sert a lancer MySQL sur le port 3306; Postman sert a tester les endpoints REST sans passer par Angular."
    if 4 <= num <= 12:
        return "Spring Boot de base: dans notre projet, Produit est adapte en Game. Les couches sont model (entites JPA), repository (JpaRepository), service (logique metier), controller (REST/MVC)."
    if 13 <= num <= 20:
        return "Persistance avancee: Game est lie a Genre avec @ManyToOne, Genre possede une liste de games avec @OneToMany. Les methodes findBy..., @Query JPQL, tri et recherche sont dans gamesRepository puis exposees par gamesService."
    if 21 <= num <= 28:
        return "REST: GameRESTController expose les operations CRUD: GET /api/all, GET /api/getbyid/{id}, POST /api/addgame, PUT /api/updategame, DELETE /api/delgame/{id}, et GET /api/gamesgenre/{idGenre}."
    if 29 <= num <= 32:
        return "Spring Data REST: le cours montre @RepositoryRestResource. Notre projet utilise surtout des @RestController manuels. GameService.extractGames cote Angular accepte quand meme un format _embedded si une API Spring Data REST est ajoutee plus tard."
    if 33 <= num <= 48:
        return "Angular: projet Angular 18 standalone. Pas de AppModule classique; les composants importent CommonModule, FormsModule, RouterLink, etc. Bootstrap est installe pour le style."
    if 49 <= num <= 66:
        return "CRUD Angular: navbar dans app.component.html; GamesComponent liste les jeux avec @for; AddGameComponent ajoute; UpdateGameComponent modifie; ActivatedRoute lit l'id; Router navigue vers les pages."
    if 67 <= num <= 85:
        return "Categories: Categorie est adaptee en Genre. Les genres sont servis par /genre, lies aux games, selectionnes dans les formulaires, affiches dans les listes et utilises dans les recherches."
    if 86 <= num <= 96:
        return "Recherche et communication: recherche par genre via API, recherche par nom via API et pipe searchFilter. ListeGenresComponent communique avec UpdateGenreComponent via @Input/@Output et EventEmitter."
    if 97 <= num <= 137:
        return "Securite JWT: Angular envoie username/password a /api/login, Spring genere un token JWT avec les roles. AuthService stocke le token en localStorage, tokenInterceptor l'ajoute au header Authorization, Spring Security verifie avec JWTAuthorizationFilter."
    if 138 <= num <= 147:
        return "Inscription: RegisterComponent appelle /api/register, Spring encode le mot de passe avec BCrypt, ajoute le role USER, genere verificationCode et envoie un email. /api/verifyEmail/{code} active le compte."
    if 148 <= num <= 156:
        return "Images: Image est une entite avec @Lob byte[] image et @ManyToOne vers Game. Plusieurs images par jeu sont stockees en base. La liste affiche la premiere image via /api/image/loadfromFS/{gameId}, qui renvoie en realite la premiere image DB."
    return f"A relier a {project_term}: expliquer la notion du cours puis montrer le fichier equivalent dans le projet."


def build_content() -> list[str]:
    parts: list[str] = []

    parts.append(paragraph("Guide de validation professeur", "Title"))
    parts.append(paragraph("Projet: Gestion des Games / Jeux video - Spring Boot + Angular + MySQL + JWT + Images", "Subtitle"))
    parts.append(paragraph(f"Genere le {datetime.now().strftime('%d/%m/%Y a %H:%M')}"))
    parts.append(paragraph("Objectif: te donner les explications, les definitions, les chemins d'execution, les endpoints, les questions probables et les reponses courtes pour defendre le projet sans rester bloque."))

    parts.append(heading("1. Pitch de 30 secondes", 1))
    parts.append(paragraph("Mon projet est une adaptation du projet Produit/Categorie du cours en projet Game/Genre. Le backend Spring Boot expose des API REST securisees avec JWT, persiste les donnees dans MySQL via Spring Data JPA, gere les relations entre games, genres, users, roles et images. Le frontend Angular 18 consomme ces API avec HttpClient, affiche les listes, ajoute/modifie/supprime les games, gere la recherche, l'authentification, l'inscription et les images."))
    parts.append(paragraph("Phrase utile si le professeur demande pourquoi les noms different du cours: le cours parle de Produit et Categorie; dans mon application le domaine metier est Game et Genre, mais les concepts techniques sont les memes."))

    parts.append(heading("2. Vue globale de l'architecture", 1))
    for item in [
        "Backend: mini-projet-spring, application Spring Boot, port 8082, contexte /games.",
        "Frontend: mini-projet-angular, application Angular 18 standalone, port habituel 4200.",
        "Base de donnees: MySQL via XAMPP, database spring_DB.",
        "Communication: Angular appelle les endpoints REST Spring avec HttpClient.",
        "Securite: login JWT, token stocke dans localStorage, interceptor Angular, filtre JWT cote Spring.",
        "Images: plusieurs images par game, stockees dans la table image sous forme BLOB, liees a games par GAME_ID.",
    ]:
        parts.append(bullet(item))

    parts.append(heading("3. Comment lancer le projet demain", 1))
    for item in [
        "Demarrer XAMPP puis lancer MySQL.",
        "Verifier application.properties: spring.datasource.url=jdbc:mysql://localhost:3306/spring_DB?createDatabaseIfNotExist=true, ddl-auto=update.",
        "Lancer Spring Boot depuis mini-projet-spring avec ./mvnw.cmd spring-boot:run ou depuis l'IDE.",
        "Lancer Angular depuis mini-projet-angular avec npm start ou ng serve.",
        "Ouvrir Angular: http://localhost:4200.",
        "Backend direct: http://localhost:8082/games/api/all.",
        "Si la base est vide et qu'il faut recreer les donnees demo, mettre temporairement app.seed-data=true, lancer une fois, puis remettre false.",
    ]:
        parts.append(bullet(item))

    parts.append(heading("4. Fichiers essentiels a connaitre", 1))
    essential_files = [
        ("Spring main", "src/main/java/com/rayen/games/GamesApplication.java", "point d'entree, CommandLineRunner, seed-data optionnel"),
        ("Config DB", "src/main/resources/application.properties", "connexion MySQL, port, context-path, ddl-auto=update"),
        ("Entite Game", "model/games.java", "@Entity, validation, relation Genre, relation Images"),
        ("Entite Genre", "model/Genre.java", "categorie adaptee du cours"),
        ("Entite Image", "model/Image.java", "@Lob byte[] image, @ManyToOne vers games"),
        ("Repository Game", "repos/gamesRepository.java", "JpaRepository, findBy..., @Query JPQL, tri"),
        ("Service Game", "service/gameServiceImpl.java", "logique metier, CRUD, preservation des images a l'update"),
        ("REST Game", "controllers/GameRESTController.java", "endpoints CRUD consommes par Angular"),
        ("REST Image", "controllers/ImageRestController.java", "upload, load, delete image"),
        ("SecurityConfig", "security/SecurityConfig.java", "regles d'acces, CORS, JWT filter"),
        ("JWTAuthorizationFilter", "security/JWTAuthorizationFilter.java", "verifie le token et remplit SecurityContext"),
        ("Angular GameService", "src/app/services/game.service.ts", "tous les appels HTTP vers Spring"),
        ("Angular AuthService", "src/app/services/auth.service.ts", "login, token, roles, localStorage"),
        ("Angular Interceptor", "src/app/services/token.interceptor.ts", "ajoute Authorization: Bearer token"),
        ("Angular routes", "src/app/app.routes.ts", "mapping URL -> composants"),
        ("Angular liste", "src/app/games/games.component.*", "affiche games et premiere image"),
        ("Angular add/update", "src/app/add-game et src/app/update-game", "formulaires et upload image"),
    ]
    for label, path, why in essential_files:
        parts.append(bullet(f"{label}: {path} - {why}."))

    parts.append(heading("5. Backend Spring Boot en profondeur", 1))
    parts.append(heading("5.1 Couches", 2))
    for item in [
        "Model: classes annotees @Entity. Elles representent les tables MySQL.",
        "Repository: interfaces qui heritent de JpaRepository. Elles donnent save, findById, findAll, deleteById sans les coder.",
        "Service: interface gamesService et implementation gameServiceImpl. Elle centralise la logique metier.",
        "Controller: @RestController pour les API JSON, @Controller pour les vues Thymeleaf restantes.",
    ]:
        parts.append(bullet(item))

    parts.append(heading("5.2 Entites et relations", 2))
    for item in [
        "games: idGame, nomGame, prixGame, dateCreation, genre, images, imagePath.",
        "Genre: idGenre, nomGenre, descriptionGenre, gamesList.",
        "Image: idImage, name, type, image byte[], game.",
        "AppUser: username, password, enabled, verificationCode, email, roles.",
        "AppRole: roleName.",
        "@ManyToOne Game -> Genre: plusieurs games peuvent avoir le meme genre.",
        "@OneToMany Genre -> gamesList: un genre peut contenir plusieurs games. @JsonIgnore evite la boucle JSON.",
        "@OneToMany Game -> images et @ManyToOne Image -> Game: un game peut avoir plusieurs images.",
        "@ManyToMany AppUser -> AppRole: un utilisateur peut avoir plusieurs roles et un role peut appartenir a plusieurs utilisateurs.",
    ]:
        parts.append(bullet(item))

    parts.append(heading("5.3 Pourquoi @JsonIgnore ?", 2))
    parts.append(paragraph("Sans @JsonIgnore, Jackson peut serialiser Game -> Genre -> gamesList -> Game -> Genre... et creer une boucle infinie. On ignore certains liens dans le JSON pour garder des reponses API propres."))

    parts.append(heading("5.4 Repository et JPQL", 2))
    for item in [
        "findByNomGame(String nom): requete derivee par nom exact.",
        "findByNomGameContains(String nom): recherche contenant une chaine.",
        "findByNomPrix(String nom, Double prix): @Query JPQL avec parametres positionnels.",
        "findByNomPrixParam(@Param): meme idee avec parametres nommes.",
        "findByGenre(Genre genre): recherche par entite genre.",
        "findByGenreIdGenre(Long id): recherche par id d'une relation imbriquee.",
        "findByOrderByNomGameAsc(): tri par nom ascendant.",
        "trierGamesNomsPrix(): JPQL order by nom asc, prix desc.",
    ]:
        parts.append(bullet(item))
    parts.append(paragraph("JPQL travaille avec les noms des entites et attributs Java, pas directement avec les noms SQL des tables. Exemple: select i from games i where i.nomGame like ..."))

    parts.append(heading("5.5 Service layer", 2))
    parts.append(paragraph("Le service evite que les controllers parlent directement aux repositories. Cela permet de centraliser la logique metier. Exemple important dans ce projet: updateGame ne sauvegarde pas directement l'objet recu d'Angular; il charge l'entite existante, modifie les champs simples et preserve les images existantes."))

    parts.append(heading("5.6 REST API principale", 2))
    endpoints = [
        ("GET", "/games/api/all", "retourne tous les games"),
        ("GET", "/games/api/getbyid/{id}", "consulte un game par id"),
        ("POST", "/games/api/addgame", "cree un game depuis un JSON"),
        ("PUT", "/games/api/updategame", "modifie un game"),
        ("DELETE", "/games/api/delgame/{id}", "supprime un game"),
        ("GET", "/games/api/gamesgenre/{idGenre}", "recherche par genre"),
        ("GET", "/games/api/gamesByName/{nom}", "recherche par nom"),
        ("GET", "/games/genre", "retourne tous les genres"),
        ("POST", "/games/api/image/uplaodImageProd/{idGame}", "ajoute une image DB a un game"),
        ("GET", "/games/api/image/loadfromFS/{gameId}", "retourne la premiere image du game; nom historique mais comportement DB"),
        ("GET", "/games/api/image/load/{idImage}", "retourne une image par son id"),
        ("DELETE", "/games/api/image/delete/{idImage}", "supprime une image"),
    ]
    for method, url, desc in endpoints:
        parts.append(code(f"{method} {url} - {desc}"))

    parts.append(heading("5.7 Images: explication propre", 2))
    parts.append(paragraph("La solution demandee pour le sprint 03 est: plusieurs images par objet, stockees dans la base. Dans ce projet, l'objet est games et les images sont dans l'entite Image. L'image est stockee dans un byte[] avec @Lob, et la colonne GAME_ID lie l'image au game."))
    for item in [
        "Quand Angular ajoute une image, il construit un FormData avec la cle image.",
        "GameService.uploadImageGame appelle POST /api/image/uplaodImageProd/{idGame}.",
        "ImageServiceImpl.uplaodImageProd charge le vrai game avec gameRepository.findById(idProd).orElseThrow().",
        "Il sauvegarde Image.builder().name(...).type(...).image(file.getBytes()).game(p).build().",
        "La liste Angular affiche <img src=\"apiurl + '/image/loadfromFS/' + game.idGame\">.",
        "Malgre le nom loadfromFS, le controller appelle getFirstImageForGame et renvoie la premiere image DB triee par idImage.",
        "image_path peut rester NULL: il appartenait a l'ancienne strategie stockage dossier. Pour la solution sprint 03, le lien important est image.GAME_ID.",
    ]:
        parts.append(bullet(item))

    parts.append(heading("5.8 application.properties", 2))
    parts.append(code("spring.datasource.url=jdbc:mysql://localhost:3306/spring_DB?createDatabaseIfNotExist=true&useSSL=false&serverTimezone=UTC"))
    parts.append(code("spring.jpa.hibernate.ddl-auto=update"))
    parts.append(code("server.port=8082"))
    parts.append(code("server.servlet.context-path=/games"))
    parts.append(code("app.seed-data=false"))
    parts.append(paragraph("ddl-auto=update signifie que Hibernate adapte le schema sans supprimer les donnees. Avant, create recreait les tables a chaque lancement et pouvait effacer les images. app.seed-data=false evite de reinserer les donnees demo a chaque run."))

    parts.append(heading("6. Angular en profondeur", 1))
    parts.append(heading("6.1 Standalone", 2))
    parts.append(paragraph("Le projet Angular est en mode standalone. Chaque composant declare ses imports dans @Component: CommonModule pour @if/@for et pipes communs, FormsModule pour ngModel, RouterLink pour les liens. app.config.ts fournit provideRouter et provideHttpClient."))
    parts.append(heading("6.2 Data binding", 2))
    for item in [
        "Interpolation {{game.nomGame}}: afficher une valeur dans le HTML.",
        "Property binding [routerLink]: lier une propriete HTML/Angular a une expression TS.",
        "Event binding (click): appeler une methode TS depuis le HTML.",
        "Two-way binding [(ngModel)]: synchroniser formulaire et variable TS.",
        "@for: boucle moderne Angular pour afficher les tableaux.",
        "@if/@else: conditions modernes Angular.",
    ]:
        parts.append(bullet(item))

    parts.append(heading("6.3 Composants principaux", 2))
    for item in [
        "GamesComponent: charge games avec GameService.listeGame(), affiche tableau, image et actions admin.",
        "AddGameComponent: formulaire d'ajout, selection genre, upload image apres creation du game.",
        "UpdateGameComponent: recupere id via ActivatedRoute, charge game, modifie champs, ajoute/supprime images.",
        "RechercheParGenreComponent: liste les genres puis appelle /api/gamesgenre/{idGenre}.",
        "RechercheParNomComponent: recherche via API et pipe searchFilter.",
        "ListeGenresComponent + UpdateGenreComponent: demonstration @Input/@Output/EventEmitter.",
        "LoginComponent/RegisterComponent/VerifEmailComponent: authentification et inscription.",
    ]:
        parts.append(bullet(item))

    parts.append(heading("6.4 Services Angular", 2))
    parts.append(paragraph("GameService centralise les appels backend. AuthService centralise login, token, roles, expiration, localStorage. Cela evite de dupliquer HttpClient et les URLs dans les composants."))
    parts.append(heading("6.5 Router", 2))
    for item in [
        "/games -> GamesComponent",
        "/add-game -> AddGameComponent avec guard admin",
        "/updateGame/:id -> UpdateGameComponent",
        "/rechercheParGenre -> RechercheParGenreComponent",
        "/rechercheParNom -> RechercheParNomComponent",
        "/listeGenres -> ListeGenresComponent",
        "/login -> LoginComponent",
        "/register -> RegisterComponent",
        "/verifEmail -> VerifEmailComponent",
    ]:
        parts.append(bullet(item))

    parts.append(heading("7. Securite JWT", 1))
    parts.append(heading("7.1 Chemin complet du login", 2))
    for item in [
        "L'utilisateur saisit username/password dans LoginComponent.",
        "AuthService.login envoie POST /games/api/login.",
        "AuthController utilise AuthenticationManager pour verifier les identifiants.",
        "MyUserDetailsService charge AppUser depuis la base et transforme les roles en GrantedAuthority ROLE_ADMIN/ROLE_USER.",
        "Si correct, AuthController cree un JWT avec subject=username, roles, date emission, date expiration et signature.",
        "Angular recupere le token, AuthService.saveToken le met dans localStorage et decode les roles.",
        "tokenInterceptor ajoute Authorization: Bearer <token> aux appels suivants.",
        "JWTAuthorizationFilter verifie signature/expiration et remplit SecurityContextHolder.",
        "SecurityConfig autorise ou refuse selon les requestMatchers et les roles.",
    ]:
        parts.append(bullet(item))
    parts.append(heading("7.2 Questions securite tres probables", 2))
    qa_security = [
        ("Pourquoi stateless ?", "Parce qu'avec JWT le serveur ne garde pas de session. Chaque requete porte sa preuve d'authentification dans le header Authorization."),
        ("Ou est stocke le token ?", "Dans localStorage cote Angular. AuthService le charge et le decode."),
        ("Pourquoi BCrypt ?", "Pour ne pas stocker les mots de passe en clair. BCrypt produit un hash sale et lent a casser."),
        ("Pourquoi un interceptor ?", "Pour ajouter automatiquement le token a toutes les requetes sans repeter du code dans chaque methode du service."),
        ("Pourquoi CORS ?", "Angular tourne sur localhost:4200 et Spring sur localhost:8082. Ce sont deux origins differentes, donc le backend doit autoriser les requetes cross-origin."),
        ("Que contient le JWT ?", "Le username dans subject, les roles dans claims, une date d'expiration et une signature."),
    ]
    for q, a in qa_security:
        parts.append(paragraph(f"Q: {q}\nR: {a}"))

    parts.append(heading("8. Inscription et verification email", 1))
    for item in [
        "RegisterComponent envoie le user a /api/register.",
        "AuthController verifie si username existe deja.",
        "Le mot de passe est encode avec BCrypt.",
        "enabled=false au depart.",
        "verificationCode est un UUID.",
        "Un role USER est ajoute.",
        "EmailService envoie un lien ou code de confirmation.",
        "VerifEmailComponent appelle /api/verifyEmail/{code}.",
        "Si le code existe, enabled devient true.",
        "MyUserDetailsService refuse implicitement un compte disabled car il retourne User(..., enabled, ...).",
    ]:
        parts.append(bullet(item))

    parts.append(heading("9. Postman: tests a savoir faire", 1))
    postman_tests = [
        ("Login", "POST http://localhost:8082/games/api/login", '{"username":"manager","password":"gameworld"}'),
        ("Lister games", "GET http://localhost:8082/games/api/all", "Header Authorization: Bearer <token> si necessaire"),
        ("Ajouter game", "POST http://localhost:8082/games/api/addgame", '{"nomGame":"Test","prixGame":1000,"dateCreation":"2026-05-08","genre":{"idGenre":1}}'),
        ("Modifier game", "PUT http://localhost:8082/games/api/updategame", '{"idGame":1,"nomGame":"New name","prixGame":1500,"dateCreation":"2026-05-08","genre":{"idGenre":1}}'),
        ("Supprimer game", "DELETE http://localhost:8082/games/api/delgame/1", "pas de body"),
        ("Upload image", "POST http://localhost:8082/games/api/image/uplaodImageProd/1", "Body form-data: key=image, type File"),
        ("Afficher image", "GET http://localhost:8082/games/api/image/loadfromFS/1", "renvoie les bytes de la premiere image du game"),
    ]
    for name, endpoint, body in postman_tests:
        parts.append(paragraph(f"{name}: {endpoint}\nBody/Header: {body}"))

    parts.append(heading("10. Questions pieges et reponses", 1))
    qa = [
        ("Pourquoi le nom de classe games est en minuscule ?", "Ce n'est pas ideal Java; normalement on ecrit Game. Le projet a garde le nom issu de l'atelier, mais le fonctionnement JPA reste correct."),
        ("Pourquoi image_path est NULL ?", "Parce que la solution retenue stocke les images dans la table image. image_path et uploadFS sont des restes de l'ancienne version stockage dossier."),
        ("Quelle colonne lie une image a un game ?", "La colonne GAME_ID dans la table image, creee par @JoinColumn(name = \"GAME_ID\") dans Image."),
        ("Comment afficher la premiere image ?", "Le front appelle /api/image/loadfromFS/{gameId}; le backend recherche findFirstByGameIdGameOrderByIdImageAsc(gameId)."),
        ("Pourquoi charger le vrai game avant de sauvegarder Image ?", "Pour que JPA connaisse l'entite parent existante et mette correctement GAME_ID."),
        ("Pourquoi updateGame ne sauvegarde pas directement l'objet Angular ?", "Parce que l'objet recu peut ne pas contenir toutes les relations. On charge l'existant et on modifie seulement les champs simples pour ne pas perdre les images."),
        ("Pourquoi @Lob ?", "Pour stocker un contenu volumineux, ici le tableau de bytes de l'image."),
        ("Pourquoi @Basic(fetch = FetchType.LAZY) sur l'image ?", "Pour eviter de charger les bytes lourds inutilement quand on manipule seulement les metadonnees."),
        ("Quelle difference entre @Controller et @RestController ?", "@Controller retourne des vues HTML; @RestController retourne directement JSON ou bytes."),
        ("Quelle difference entre @RequestBody et @RequestParam ?", "@RequestBody lit le JSON du body; @RequestParam lit un parametre de formulaire ou query, par exemple le fichier MultipartFile."),
        ("Quelle difference entre @PathVariable et @RequestParam ?", "@PathVariable vient de l'URL /id; @RequestParam vient de ?param=x ou form-data."),
        ("Pourquoi utiliser Observable dans Angular ?", "Les appels HTTP sont asynchrones. Observable permet de subscribe au resultat quand il arrive."),
        ("Pourquoi subscribe ?", "Sans subscribe, l'appel HTTP ne s'execute pas dans la plupart des cas Angular HttpClient."),
        ("Pourquoi FormsModule ?", "Pour utiliser [(ngModel)] dans les formulaires template-driven."),
        ("Pourquoi ActivatedRoute ?", "Pour lire l'id dans /updateGame/:id."),
        ("Pourquoi Router ?", "Pour naviguer apres ajout, modification ou login."),
        ("Pourquoi un Guard ?", "Pour proteger une route cote Angular selon le role, ici add-game pour admin."),
        ("Est-ce que le Guard suffit pour la securite ?", "Non. Le vrai controle doit etre aussi cote backend avec Spring Security; le guard ameliore seulement l'UX."),
        ("Pourquoi @JsonIgnore dans Genre ?", "Pour eviter la recursion JSON entre Genre et gamesList."),
        ("Pourquoi Spring Data REST n'est pas central ici ?", "Le projet utilise des controllers REST manuels. C'est equivalent pour le CRUD et donne plus de controle sur les endpoints."),
        ("Que fait ddl-auto=update ?", "Hibernate garde les donnees et ajuste le schema. create supprimait/recreait les tables."),
        ("Que fait app.seed-data=false ?", "Le CommandLineRunner ne reinjecte pas les donnees demo. On evite les doublons/remplacements."),
        ("Comment tester que l'image est bien liee ?", "En SQL: select id_image, game_id, name, type from image; game_id doit etre non null et correspondre a games.id_game."),
    ]
    for q, a in qa:
        parts.append(paragraph(f"Q: {q}\nR: {a}"))

    parts.append(heading("11. Correspondance avec les 156 sections du cours", 1))
    parts.append(paragraph("Cette partie sert a ne pas paniquer si le professeur cite une section precise. Le mot Produit du cours correspond a Game dans ton projet; le mot Categorie correspond a Genre."))
    for idx, title in enumerate(COURSE_SECTIONS, start=1):
        parts.append(heading(f"{idx}. {title}", 3))
        parts.append(paragraph(section_note(idx, title)))

    parts.append(heading("12. Script de demonstration conseille", 1))
    demo_steps = [
        "Montrer XAMPP/MySQL lance.",
        "Montrer application.properties: database spring_DB, ddl-auto=update, context-path /games.",
        "Lancer Spring et ouvrir /games/api/all.",
        "Lancer Angular et ouvrir /games.",
        "Se connecter avec un compte admin existant.",
        "Ajouter un game avec genre et image.",
        "Montrer dans MySQL que games contient le game et image contient une ligne avec GAME_ID.",
        "Retourner a la liste Angular et montrer que la premiere image s'affiche.",
        "Modifier le game, changer le genre, ajouter une autre image.",
        "Montrer la recherche par genre puis par nom.",
        "Expliquer JWT: token dans localStorage, interceptor, requestMatchers.",
        "Montrer Postman si demande: login puis appel protege avec Authorization Bearer.",
    ]
    for step in demo_steps:
        parts.append(bullet(step))

    parts.append(heading("13. Verification SQL rapide", 1))
    sqls = [
        "select id_game, nom_game, prix_game, genre_id_genre, image_path from games;",
        "select id_image, game_id, name, type, length(image) as bytes from image;",
        "select * from app_user;",
        "select * from app_role;",
        "delete from image where game_id is null;",
    ]
    for statement in sqls:
        parts.append(code(statement))
    parts.append(paragraph("Si game_id est NULL pour une image, cette image n'est pas liee a un game et ne peut pas etre affichee dans la liste. Il faut la supprimer ou la re-uploader avec le flux corrige."))

    parts.append(heading("14. Ce que tu dois dire si tu es bloque", 1))
    for item in [
        "Je vais suivre le chemin de la requete: composant Angular -> service Angular -> endpoint Spring -> service Spring -> repository -> base MySQL.",
        "Pour une image, je verifie d'abord la table image et la colonne GAME_ID.",
        "Pour un probleme de securite, je verifie le token dans localStorage, l'interceptor, puis SecurityConfig et JWTAuthorizationFilter.",
        "Pour une relation JPA, je regarde les annotations @ManyToOne, @OneToMany et @JoinColumn.",
        "Pour un probleme Angular, je verifie le routeur, le composant, le service, puis la console reseau du navigateur.",
    ]:
        parts.append(bullet(item))

    parts.append(heading("15. Resume ultra court a memoriser", 1))
    parts.append(paragraph("Spring Boot fournit les API et la persistance. Angular fournit l'interface. MySQL garde les donnees. JPA mappe les classes vers les tables. Repository fait l'acces donnees. Service contient la logique metier. Controller expose les endpoints. JWT securise les appels. Interceptor Angular ajoute le token. Les images sont des BLOBs dans la table image et sont reliees aux games par GAME_ID."))

    return parts


CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>
"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>
"""

DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>
"""

STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/>
    <w:rPr><w:sz w:val="22"/><w:szCs w:val="22"/><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/></w:rPr>
    <w:pPr><w:spacing w:after="120"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Title">
    <w:name w:val="Title"/>
    <w:rPr><w:b/><w:sz w:val="44"/><w:szCs w:val="44"/><w:color w:val="1F4E79"/></w:rPr>
    <w:pPr><w:spacing w:after="180"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Subtitle">
    <w:name w:val="Subtitle"/>
    <w:rPr><w:i/><w:sz w:val="26"/><w:szCs w:val="26"/><w:color w:val="555555"/></w:rPr>
    <w:pPr><w:spacing w:after="180"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:rPr><w:b/><w:sz w:val="32"/><w:szCs w:val="32"/><w:color w:val="1F4E79"/></w:rPr>
    <w:pPr><w:spacing w:before="240" w:after="120"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:rPr><w:b/><w:sz w:val="26"/><w:szCs w:val="26"/><w:color w:val="2F5597"/></w:rPr>
    <w:pPr><w:spacing w:before="180" w:after="100"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/>
    <w:rPr><w:b/><w:sz w:val="23"/><w:szCs w:val="23"/><w:color w:val="404040"/></w:rPr>
    <w:pPr><w:spacing w:before="120" w:after="60"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Code">
    <w:name w:val="Code"/>
    <w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="19"/><w:szCs w:val="19"/><w:color w:val="333333"/></w:rPr>
    <w:pPr><w:spacing w:after="80"/><w:shd w:fill="F2F2F2"/></w:pPr>
  </w:style>
</w:styles>
"""


def create_docx() -> None:
    body = "\n".join(build_content())
    document = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {body}
    <w:sectPr>
      <w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="708" w:footer="708" w:gutter="0"/>
    </w:sectPr>
  </w:body>
</w:document>
"""

    core = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>Guide validation professeur - Gestion des Games</dc:title>
  <dc:creator>Codex</dc:creator>
  <cp:lastModifiedBy>Codex</cp:lastModifiedBy>
  <dcterms:created xsi:type="dcterms:W3CDTF">{datetime.utcnow().isoformat()}Z</dcterms:created>
  <dcterms:modified xsi:type="dcterms:W3CDTF">{datetime.utcnow().isoformat()}Z</dcterms:modified>
</cp:coreProperties>
"""

    app = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Codex</Application>
</Properties>
"""

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    if OUTPUT.exists():
        OUTPUT.unlink()

    with zipfile.ZipFile(OUTPUT, "w", zipfile.ZIP_DEFLATED) as docx:
        docx.writestr("[Content_Types].xml", CONTENT_TYPES)
        docx.writestr("_rels/.rels", RELS)
        docx.writestr("word/_rels/document.xml.rels", DOC_RELS)
        docx.writestr("word/document.xml", document)
        docx.writestr("word/styles.xml", STYLES)
        docx.writestr("docProps/core.xml", core)
        docx.writestr("docProps/app.xml", app)


if __name__ == "__main__":
    create_docx()
    print(str(OUTPUT))
