#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    
    liste_c = []
    liste_o = []
    liste_c.append(s[0])
    liste_o.append(1)
    for i in range(1,len(s)):
        if s[i] == s[i-1]:
            liste_o[len(liste_o)-1] += 1
        else:
            liste_c.append(s[i])
            liste_o.append(1)

    return list(zip(liste_c, liste_o))


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    
    liste_c = []
    liste_o = []
    liste_c.append(s[0])
    liste_o.append(1)
    for i in range(1,len(s)):
        if s[i] == s[i-1]:
            liste_o[len(liste_o)-1] += 1
        else:
            liste_c.append(s[i])
            liste_o.append(1)

    return list(zip(liste_c, liste_o))

    return []
    

#### Fonction principale


def main():
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
