# Données de formulaire { #form-data }

Lorsque vous devez recevoir des champs de formulaire au lieu de JSON, vous pouvez utiliser `Form`.

/// note | Remarque

Pour utiliser les formulaires, installez d'abord [`python-multipart`](https://github.com/Kludex/python-multipart).

Ajoutez-le à votre projet :

```console
$ uv add python-multipart
```

///

## Importer `Form` { #import-form }

Importez `Form` depuis `fastapi` :

{* ../../docs_src/request_forms/tutorial001.py hl[3] *}

## Définir les paramètres `Form` { #define-form-parameters }

Créez des paramètres de formulaire comme vous le feriez pour `Body` ou `Query` :

{* ../../docs_src/request_forms/tutorial001.py hl[9] *}

Par exemple, dans l'une des manières dont la spécification OAuth2 peut être utilisée (appelée « password flow »), il est requis d'envoyer un `username` et un `password` comme champs de formulaire.

La <dfn title="spécification">spécification</dfn> exige que les champs soient exactement nommés `username` et `password`, et qu'ils soient envoyés en tant que champs de formulaire, pas en JSON.

Avec `Form`, vous pouvez déclarer les mêmes configurations que pour `Body` (ainsi que `Query`, `Path`, `Cookie`), y compris la validation, des exemples, un alias (p. ex. `user-name` au lieu de `username`), etc.

/// note | Remarque

`Form` est une classe qui hérite directement de `Body`.

///

/// tip | Astuce

Pour déclarer des corps de formulaire, vous devez utiliser `Form` explicitement, car sinon les paramètres seraient interprétés comme des paramètres de requête ou des paramètres de corps (JSON).

///

## Champs de formulaire booléens { #boolean-form-fields }

Les navigateurs omettent les cases à cocher non cochées lors de l'envoi des formulaires HTML. Déclarez un paramètre de formulaire booléen avec une valeur par défaut de `False` pour recevoir `False` lorsque la case n'est pas cochée :

{* ../../docs_src/request_forms/tutorial002.py hl[9] *}

Une case cochée envoie sa valeur, qui est par défaut `"on"`. **FastAPI** accepte `"on"` comme `True`.

## À propos des « champs de formulaire » { #about-form-fields }

La manière dont les formulaires HTML (`<form></form>`) envoient les données au serveur utilise normalement un encodage « spécial » pour ces données, différent de JSON.

**FastAPI** s'assure de lire ces données au bon endroit au lieu de JSON.

/// warning | `Json` dans un champ de formulaire

Un champ de formulaire contenant du JSON reste une donnée de formulaire. Si vous déclarez le champ avec `Json[Item]` de Pydantic, Pydantic analyse le texte de ce champ après que **FastAPI** a lu le formulaire. Un navigateur peut envoyer le formulaire depuis une autre origine sans requête préliminaire CORS.

Vous avez rarement besoin de `Json` de Pydantic dans un champ de formulaire, et nous déconseillons son utilisation ici. Si l'envoi du formulaire modifie des données, réfléchissez à la manière dont votre application empêche la falsification de requêtes intersites (CSRF).

///

/// note | Détails techniques

Les données issues des formulaires sont normalement encodées avec le « type de média » `application/x-www-form-urlencoded`.

Mais lorsque le formulaire inclut des fichiers, il est encodé en `multipart/form-data`. Vous lirez la gestion des fichiers dans le chapitre suivant.

Vous pouvez utiliser `Form(media_type="multipart/form-data")` pour décrire un formulaire multipart dans OpenAPI. Le définir sur un seul paramètre suffit lorsque vous combinez des paramètres ou des modèles de formulaire.

Si vous voulez en savoir plus sur ces encodages et les champs de formulaire, consultez les [documents web de la <abbr title="Mozilla Developer Network - Réseau des développeurs Mozilla">MDN</abbr> pour `POST`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/POST).

///

/// warning | Alertes

Vous pouvez déclarer plusieurs paramètres `Form` dans un *chemin d'accès*, mais vous ne pouvez pas aussi déclarer des champs `Body` que vous vous attendez à recevoir en JSON, car la requête aura le corps encodé en `application/x-www-form-urlencoded` au lieu de `application/json`.

Ce n'est pas une limitation de **FastAPI**, cela fait partie du protocole HTTP.

///

## Récapitulatif { #recap }

Utilisez `Form` pour déclarer les paramètres d'entrée des données de formulaire.
