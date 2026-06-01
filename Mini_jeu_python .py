import random
import time

# Fonction pour créer le labyrinthe
def create_maze(size):
    maze = []
    for _ in range(size):
        row = []
        for _ in range(size):
            row.append(0)  # Ajouter une cellule vide
        maze.append(row)
       
    maze[0][0] = 0  # Position de départ
    sorties = [
        (0, size - 1),        # Coin supérieur droit
        (size - 1, 0),        # Coin inférieur gauche
        (size - 1, size - 1)  # Coin inférieur droit
    ]
   
    position_sortie = random.choice(sorties)  # Choisir une sortie aléatoire
    maze[position_sortie[0]][position_sortie[1]] = 2  # Marquer la sortie avec "2"
     
    total = size * size
    nbm  = total * 0.3  # 30% des cases sont des murs
   
    while nbm > 0:
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        if (x, y) != (0, 0) and (x, y) != position_sortie and maze[x][y] == 0:
            maze[x][y] = 1  # Ajouter un mur
            nbm -= 1  
    return maze, position_sortie

# Dictionnaire pour afficher les éléments dans le labyrinthe
dico = { 0: ' ',  1: '#', 2: 'S'}

# Fonction pour afficher le labyrinthe
def draw_maze(maze, dico):
    for ligne in maze:
        chaine = ''
        for cellule in ligne:
            chaine += dico[cellule]  # Traduire chaque cellule avec le dictionnaire
        print(chaine)
       
# Fonction pour créer le personnage
def create_perso(start):
    return {"char": "o", "x": start[0], "y": start[1]}  # Caractère et position initiale

# Afficher le labyrinthe avec le personnage
def draw_maze_with_char(maze, dico, perso):
    for x, row in enumerate(maze):  
        chaine = ''  
        for y, cell in enumerate(row):  
            if x == perso["x"] and y == perso["y"]:
                chaine += perso["char"]  # Ajouter le caractère du personnage
            else:  
                chaine += dico[cell]  
        print(chaine)  

# Fonction pour mettre à jour la position du personnage
def update_p(letter, p):
    if letter == "z":  # Haut
        p["x"] -= 1
    elif letter == "q":  # Gauche
        p["y"] -= 1
    elif letter == "s":  # Bas
        p["x"] += 1
    elif letter == "d":  # Droite
        p["y"] += 1

# Vérifier et mettre à jour la position du personnage dans le labyrinthe
def update_p_checked(maze, m, p):
    new_x, new_y = p["x"], p["y"]
    if m == "z":
        new_x -= 1
    elif m == "q":
        new_y -= 1
    elif m == "s":
        new_x += 1
    elif m == "d":
        new_y += 1
    # Vérification que la position est valide
    if 0 <= new_x < len(maze) and 0 <= new_y < len(maze[0]):
        if maze[new_x][new_y] != 1:  # Si ce n'est pas un mur
            p["x"], p["y"] = new_x, new_y  

# Fonction pour créer des objets dans le labyrinthe
def create_items(maze, num_items, position_sortie):
    items = []
    while len(items) < num_items:  
        x, y = random.randint(0, len(maze) - 1), random.randint(0, len(maze[0]) - 1)  
        if maze[x][y] == 0 and (x, y) != (0, 0) and (x, y) != position_sortie:
            items.append({"char": "w", "x": x, "y": y})  # Ajouter un objet
    return items  

# Afficher le labyrinthe avec le personnage et les objets
def draw_maze_with_char_and_items(maze, dico, items, perso):
    matrice_modifiee = [[dico[cell] for cell in row] for row in maze]
    matrice_modifiee[perso["x"]][perso["y"]] = perso["char"]
    for item in items:
        matrice_modifiee[item["x"]][item["y"]] = item["char"]  # Ajouter les objets
    print("\nLabyrinthe avec le personnage et les objets:")
    for ligne in matrice_modifiee:
        print(" ".join(ligne))

# Vérifier si le personnage a ramassé un objet
def collect_item(perso, items):
    for item in items:
        if (perso["x"], perso["y"]) == (item["x"], item["y"]):  
            items.remove(item)  # Retirer l'objet
            return True
    return False  

# Fonction pour créer des pièges dans le labyrinthe
def create_traps(maze, num_traps, position_sortie):
    traps = []
    while len(traps) < num_traps:  
        x, y = random.randint(0, len(maze) - 1), random.randint(0, len(maze[0]) - 1)
        if maze[x][y] == 0 and (x, y) != (0, 0) and (x,y)!=position_sortie:  
            traps.append((x, y))  # Ajouter un piège
    return traps

# Créer le personnage avec des vies
def create_perso_with_lives(start, lives):
    return {"char": "o", "x": start[0], "y": start[1], "lives": lives}

# Vérifier si le personnage est tombé dans un piège
def check_trap_and_update_lives(perso, traps):
    if (perso["x"], perso["y"]) in traps:
        print("Vous êtes tombé dans un piège ! Vous perdez une vie.")
        perso["lives"] -= 1
        perso["x"], perso["y"] = (0, 0)  # Retour à la position de départ
        if perso["lives"] <= 0:
            print("Vous n'avez plus de vies. Game over.")
            return True
    return False

# Fonction pour afficher le labyrinthe avec les pièges
def draw_maze_with_char_and_items_traps(maze, dico, items, perso, traps):
    matrice_modifiee = [[dico[cell] for cell in row] for row in maze]
    matrice_modifiee[perso["x"]][perso["y"]] = perso["char"]
    for item in items:
        matrice_modifiee[item["x"]][item["y"]] = item["char"]
    for trap in traps:
        matrice_modifiee[trap[0]][trap[1]] = "T"  # Marquer les pièges avec "T"
    print("\nLabyrinthe avec le personnage, les objets et les pièges:")
    for ligne in matrice_modifiee:
        print(" ".join(ligne))
    print(f"Vies restantes: {perso['lives']}")

# Fonction pour créer des clés et des portes dans le labyrinthe
def create_keys_and_doors(maze, num_keys, num_doors, position_sortie):
    keys = []  
    doors = []  
    while len(keys) < num_keys:
        x, y = random.randint(0, len(maze) - 1), random.randint(0, len(maze[0]) - 1)
        if maze[x][y] == 0 and (x, y) not in keys and (x, y) not in doors and (x, y) != (0, 0) and (x, y) != position_sortie:
            keys.append((x, y))

    while len(doors) < num_doors:
        x, y = random.randint(0, len(maze) - 1), random.randint(0, len(maze[0]) - 1)
        if maze[x][y] == 0 and (x, y) not in keys and (x, y) not in doors and (x, y) != (0, 0) and (x, y) != position_sortie:
            doors.append((x, y))
    return keys, doors    

# Créer un personnage avec des clés et des vies
def create_perso_with_lives_keys_door(start, lives):
    return {"char": "o", "x": start[0], "y": start[1], "lives": lives, "keys": 0}

# Fonction pour afficher le labyrinthe complet avec les clés, portes, objets et pièges
def draw_maze_char_and_items_traps_keys_doors(maze, dico, items, perso, traps, keys, doors):
    matrice_modifiee = [[dico[cell] for cell in row] for row in maze]
    matrice_modifiee[perso["x"]][perso["y"]] = perso["char"]
    for item in items:
        matrice_modifiee[item["x"]][item["y"]] = item["char"]
    for key in keys:
        matrice_modifiee[key[0]][key[1]] = "K"
    for door in doors:
        matrice_modifiee[door[0]][door[1]] = "D"
    for trap in traps:
        matrice_modifiee[trap[0]][trap[1]] = "T"  
    print("\nLabyrinthe avec le personnage, les objets, les pièges, les clés, les portes:")
    for ligne in matrice_modifiee:
        print(" ".join(ligne))
    print(f"Vies restantes: {perso['lives']}, Clés collectées: {perso['keys']}")

# Vérifier si le personnage ramasse une clé
def collect_key(perso, keys):
    for key in keys:
        if (perso["x"], perso["y"]) == key:  # Vérifie la position du personnage et de la clé
            print("Vous avez ramassé une clé!")
            keys.remove(key)  # Retirer la clé du labyrinthe
            perso["keys"] += 1  # Incrémenter le nombre de clés collectées
            return True
    return False

# Vérifier si une porte est atteinte et gérée
def check_door(perso, doors):
    if (perso["x"], perso["y"]) in doors:  # Vérifie si le personnage est sur une porte
        if perso["keys"] > 0:  # Si le joueur a des clés
            print("Vous avez ouvert une porte en utilisant une clé!")
            doors.remove((perso["x"], perso["y"]))  # Ouvrir la porte (la retirer)
            perso["keys"] -= 1  # Retirer une clé
        else:  # Si le joueur n'a pas de clé
            print("Vous avez besoin d'une clé pour ouvrir cette porte.")
            return True  # Bloque le mouvement
    return False  

# Fonction pour changer dynamiquement le labyrinthe
def change_maze_randomly(maze, num_changes=3):
    for _ in range(num_changes):
        x, y = random.randint(0, len(maze) - 1), random.randint(0, len(maze[0]) - 1)
        if maze[x][y] == 0 and (x, y) != (0, 0) and maze[x][y] != 2:  # Changer les murs
            maze[x][y] = 1  
        elif maze[x][y] == 1 and (x, y) != (0, 0) and maze[x][y] != 2:  # Inverser les murs
            maze[x][y] = 0  

# Créer des énigmes pour les portes
def create_puzzles():
    return [
        {"question": "Quel est le résultat de 3 + 7 ?", "answer": "10"},
        {"question": "Combien font 7 x 6 ?", "answer": "42"},
        {"question": "Quelle est la capitale du VietNam ?", "answer": "Hanoi"},
        {"question": "Résolvez: 15 - 7 = ?", "answer": "8"},
        {"question": "Quelle est la couleur du ciel par temps clair ?", "answer": "bleu"}
    ]

# Attribuer les énigmes aux portes
def assign_puzzles_to_doors(doors, puzzles):
    puzzles_per_door = {}
    for door in doors:
        puzzles_per_door[door] = random.choice(puzzles)  # Associe une énigme à chaque porte
    return puzzles_per_door

# Résoudre une énigme pour ouvrir une porte
def solve_puzzle(perso, doors, puzzles_per_door):
    if (perso["x"], perso["y"]) in doors:  # Si le personnage est sur une porte
        door = (perso["x"], perso["y"])
        puzzle = puzzles_per_door[door]  # Récupérer l'énigme associée
        while True:  
            print(f"Vous êtes devant une porte. Résolvez l'énigme pour l'ouvrir :")
            print(puzzle["question"])  # Afficher la question
            answer = input("Votre réponse: ")
            if answer.strip().lower() == puzzle["answer"].strip().lower():  # Réponse correcte
                print("Correct ! La porte s'ouvre.")
                doors.remove(door)  # Ouvrir la porte
                return False  
            else:  # Réponse incorrecte
                print("Faux ! La porte reste fermée. Réessayez.")

# Fonction pour afficher le labyrinthe complet avec les énigmes
def draw_maze_char_and_items_traps_keys_doors_puzzle(maze, dico, items, perso, traps, keys, doors, puzzles_per_door):
    matrice_modifiee = [[dico[cell] for cell in row] for row in maze]
    matrice_modifiee[perso["x"]][perso["y"]] = perso["char"]
    for item in items:
        matrice_modifiee[item["x"]][item["y"]] = item["char"]
    for key in keys:
        matrice_modifiee[key[0]][key[1]] = "K"
    for door in doors:
        matrice_modifiee[door[0]][door[1]] = "D"
    for trap in traps:
        matrice_modifiee[trap[0]][trap[1]] = "T"  
    print("\nLabyrinthe avec le personnage, les objets, les pièges, les clés, les portes et les énigmes:")
    for ligne in matrice_modifiee:
        print(" ".join(ligne))
    print(f"Vies restantes: {perso['lives']}, Clés collectées: {perso['keys']}")

   
def create_enemy(start):
    return {"char": "E", "x": start[0], "y": start[1]}
def move_enemy(maze, enemy, perso):
    possible_moves = []
    # Vérifier les mouvements possibles
    if enemy["x"] > 0 and maze[enemy["x"] - 1][enemy["y"]] != 1:  # Haut
        possible_moves.append(("haut", enemy["x"] - 1, enemy["y"]))
    if enemy["x"] < len(maze) - 1 and maze[enemy["x"] + 1][enemy["y"]] != 1:  # Bas
        possible_moves.append(("bas", enemy["x"] + 1, enemy["y"]))
    if enemy["y"] > 0 and maze[enemy["x"]][enemy["y"] - 1] != 1:  # Gauche
        possible_moves.append(("gauche", enemy["x"], enemy["y"] - 1))
    if enemy["y"] < len(maze[0]) - 1 and maze[enemy["x"]][enemy["y"] + 1] != 1:  # Droite
        possible_moves.append(("droite", enemy["x"], enemy["y"] + 1))  
    # Mouvement aléatoire parmi les mouvements possibles
    if possible_moves:
        move = random.choice(possible_moves)
        enemy["x"], enemy["y"] = move[1], move[2]      
    # Interaction avec le joueur
    if enemy["x"] == perso["x"] and enemy["y"] == perso["y"]:
        print("L'ennemi vous a attrapé ! Vous perdez une vie.")
        perso["lives"] -= 1
        perso["x"], perso["y"] = (0, 0)  # Ramener le joueur à la position de départ
        if perso["lives"] <= 0:
            print("Vous n'avez plus de vies. Game over.")
            return True
    return False


def draw_maze_char_and_items_traps_keys_doors_puzzle_enemy(maze, dico, items, perso, traps, keys, doors, puzzles_per_door,enemy):
    matrice_modifiee = [[dico[cell] for cell in row] for row in maze]
    matrice_modifiee[perso["x"]][perso["y"]] = perso["char"]
    for item in items:
        matrice_modifiee[item["x"]][item["y"]] = item["char"]
    for key in keys:
        matrice_modifiee[key[0]][key[1]] = "K"
    for door in doors:
        matrice_modifiee[door[0]][door[1]] = "D"
    for trap in traps:
        matrice_modifiee[trap[0]][trap[1]] = "T"
    matrice_modifiee[enemy["x"]][enemy["y"]] = enemy["char"]
    print("\nLabyrinthe avec tous les éléments:")
    for ligne in matrice_modifiee:
        print(" ".join(ligne))
    print(f"Vies restantes: {perso['lives']}, Clés collectées: {perso['keys']}")
   
   

# Début du jeu
size = int(input("Taille du labyrinthe (10 recommandé pour débutants): "))
maze, position_sortie = create_maze(size)  # Créer le labyrinthe
perso = {"char": "o", "x": 0, "y": 0}  # Initialiser le personnage

# Configurer le jeu
num_items = int(input("Nombre d'objets à collecter : "))
items = create_items(maze, num_items, position_sortie)  # Ajouter des objets
num_traps = int(input("Nombre de pièges: "))
traps = create_traps(maze, num_traps,position_sortie)  # Ajouter des pièges
perso = create_perso_with_lives((0, 0), 3)  # Ajouter des vies
perso = create_perso_with_lives_keys_door((0, 0), 3)  # Ajouter des clés et des portes
num_keys = int(input("Nombre de clés: "))
num_doors = int(input("Nombre de portes: "))
keys, doors = create_keys_and_doors(maze, num_keys, num_doors, position_sortie)  # Ajouter des clés et des portes
puzzles = create_puzzles()  # Créer des énigmes
puzzles_per_door = assign_puzzles_to_doors(doors, puzzles)  # Associer des énigmes aux portes
moves = 0
start_time = time.time()  # Lancer le chrono
enemy = create_enemy((size - 1, size - 1))
current_level = 0
bon_courage = ("ALLEZZZ - C'est Partieee. Bon courage avec vos choix")  
print(bon_courage)        


# Boucle principale du jeu
while True:
    draw_maze_char_and_items_traps_keys_doors_puzzle_enemy(maze, dico, items, perso, traps, keys, doors, puzzles_per_door,enemy)
    lettre = input("Quel déplacement ? (z=haut, q=gauche, s=bas, d=droite, x=quit): ")
    if lettre == "x":  
        print("Fin du jeu. Merci d'avoir joué!")
        break
    if lettre not in ["z", "q", "s", "d"]:  
        print("Commande invalide. Réessayez.")
        continue
   
    update_p_checked(maze, lettre, perso)  # Mettre à jour la position du personnage
   
    if perso["keys"] == 0 and (perso["x"], perso["y"]) in doors:
        if solve_puzzle(perso, doors, puzzles_per_door):  # Résoudre l'énigme
            print("Vous avez répondu incorrectement. Essayez à nouveau !")
            continue  
   
    collect_key(perso, keys)  # Ramasser une clé
    if check_door(perso, doors):  # Vérifier les portes
        continue  

    if check_trap_and_update_lives(perso, traps):  # Vérifier les pièges
        break
   
    if collect_item(perso, items):  # Ramasser un objet
        print("Objet collecté! Nombre d'objets restants:", len(items))
   
    if len(items) == 0:
        print("Vous avez ramassé tous les objets! Allez maintenant vers la sortie.")

   
    moves += 1
    if perso["x"] == position_sortie[0] and perso["y"] == position_sortie[1]:
        end_time = time.time()  
        elapsed_time = end_time - start_time  
   
        score = max(0, 1000 - (moves * 10 + int(elapsed_time * 2)))  # Calculer le score
   
        print("Vous avez gagné!")
        print(f"Temps écoulé: {elapsed_time:.2f} secondes")
        print(f"Nombre de déplacements: {moves}")
        print(f"Votre score final: {score}")
        break
    if move_enemy(maze, enemy, perso):
        break
   
   
    if perso["x"] == position_sortie[0] and perso["y"] == position_sortie[1]:
        print("Vous avez gagné!")
        break
