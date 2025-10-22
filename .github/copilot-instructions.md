# Instructions pour GitHub Copilot

## Commentaires 

Les commentaires dans le code sont essentiels pour expliquer l'intention derrière des blocs de code spécifiques, faciliter la maintenance future et améliorer la collaboration entre les développeurs. Voici quelques bonnes pratiques pour rédiger des commentaires efficaces :

1. **Soyez clair et concis** : Les commentaires doivent être faciles à comprendre et aller droit au but. Évitez les phrases longues et complexes.
2. **Expliquez le pourquoi, pas le quoi** : Concentrez-vous sur l'explication de la raison derrière une décision de code plutôt que de décrire ce que fait le code, qui devrait être évident à partir du code lui-même.
3. **Mettez à jour les commentaires** : Assurez-vous que les commentaires restent pertinents et à jour avec les modifications du code. Des commentaires obsolètes peuvent prêter à confusion.
4. **Utilisez des commentaires pour les sections complexes** : Si une section de code est particulièrement complexe ou non intuitive, utilisez des commentaires pour clarifier son fonctionnement.
5. **Évitez les commentaires évidents** : Ne commentez pas des choses évidentes ou triviales, comme `i++ // incrémente i de 1`. Concentrez-vous sur les aspects qui nécessitent une explication supplémentaire.
6. **Utilisez un style cohérent** : Adoptez un style de commentaire cohérent à travers le codebase pour faciliter la lecture et la compréhension.
7. **Incluez des informations sur les paramètres et les retours** : Pour les fonctions et les méthodes, incluez des commentaires sur les paramètres attendus et les valeurs de retour.
8. **Utilisez des balises de documentation** : Pour ce projet Python, utilisez des balises de documentation comme `"""Docstring"""` pour documenter les modules, classes et fonctions.

En suivant ces bonnes pratiques, vous contribuerez à rendre le code plus compréhensible et maintenable pour vous-même et pour les autres développeurs qui travailleront sur le projet à l'avenir.

## Style de code
Adopter un style de code cohérent est crucial pour assurer la lisibilité et la maintenabilité du code. Voici quelques directives à suivre pour maintenir un style de code uniforme dans ce projet Python :

1. **Respectez les conventions PEP 8** : Suivez les recommandations de la PEP 8 pour le style de code Python, y compris l'indentation, la longueur des lignes (maximum 79 caractères), les espaces autour des opérateurs, et les conventions de nommage.
2. **Nommage des variables et des fonctions** : Utilisez des noms descriptifs et en minuscules avec des underscores pour les variables et les fonctions (par exemple, `ma_variable`, `ma_fonction()`).
3. **Nommage des classes** : Utilisez le style CamelCase pour les noms de classes (par exemple, `MaClasse`).
4. **Utilisation des espaces** : Utilisez des espaces autour des opérateurs et après les virgules pour améliorer la lisibilité (par exemple, `a = b + c`).
5. **Lignes vides** : Utilisez des lignes vides pour séparer les fonctions et les classes, ainsi que pour séparer les blocs logiques de code à l'intérieur des fonctions.
6. **Importations** : Groupez les importations standard, tierces et locales séparément, et utilisez des lignes vides entre ces groupes.
7. **Commentaires** : Suivez les bonnes pratiques de rédaction de commentaires décrites dans la section précédente.
8. **Utilisation des docstrings** : Documentez les modules, classes et fonctions avec des docstrings conformes aux conventions de style Google ou NumPy.

## Clean Code
Le concept de "Clean Code" (code propre) est essentiel pour écrire du code qui est facile à lire, à comprendre et à maintenir. Voici quelques principes clés à suivre pour écrire du clean code dans ce projet Python :

1. **Single Responsibility Principle (SRP)** : Chaque module, classe ou fonction doit avoir une seule responsabilité ou raison de changer. Cela facilite la compréhension et la maintenance du code.
2. **Open/Closed Principle (OCP)** : Les entités de code (classes, modules, fonctions) doivent être ouvertes à l'extension mais fermées à la modification. Cela signifie que vous devriez pouvoir ajouter de nouvelles fonctionnalités sans modifier le code existant, en utilisant des abstractions et des interfaces.