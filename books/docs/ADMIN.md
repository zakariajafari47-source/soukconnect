# Guide administrateur

Créer le compte depuis le terminal de confiance après migration avec `python manage.py booksadmin adresse@example.org`. Remplacer l’adresse et saisir le mot de passe deux fois. Ouvrir ensuite le profil puis Administration.

- Rechercher un nom ou un titre. Examiner les connexions et le journal. Suspendre et réactiver les comptes ordinaires. Une suspension invalide leurs sessions.
- Les mots surveillés et les signalements distincts déclenchent une vérification humaine. Examiner le contenu, masquer ou rétablir, puis saisir la justification et clôturer. Les messages restent privés sauf le texte précisément signalé. Une sauvegarde contient des données privées, y compris les messages et les empreintes de mots de passe.
- Gérer les catégories dans les trois langues et leur rang. Une catégorie utilisée ne peut pas être supprimée. Les paramètres permettent de suspendre les publications et de communiquer une annonce générale.
- Créer une sauvegarde ou télécharger un instantané existant. Les copies locales sont dans books-data/backups. Conserver séparément books-data/photos, la clé et les paramètres privés. Ne jamais déposer ces données sur GitHub.

## Restauration hors ligne

Arrêter le serveur et tous les processus qui écrivent dans cette base. Vérifier que le fichier choisi est dans le dossier backups du même environnement. Conserver une copie externe de secours. Depuis la racine, dans l’environnement activé, remplacer les deux valeurs dans la commande.

```powershell
python manage.py restorebooks NOM_DU_FICHIER.sqlite3 --admin adresse@example.org
```

Entrer le mot de passe administrateur puis saisir RESTORE. Le programme vérifie la copie, prend une sauvegarde de précaution, restaure la base, vérifie les contraintes et l’intégrité, vide les sessions et journalise l’opération. Rétablir les photos correspondantes et relancer avec `python manage.py startbooks`. Se connecter avec un compte existant à la date choisie. Après un retour à une date antérieure, renouveler la clé secrète pour invalider les anciens liens. Vérifier le catalogue et les droits.
