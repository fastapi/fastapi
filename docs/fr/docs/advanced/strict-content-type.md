# Vérifier strictement le Content-Type { #strict-content-type-checking }

Par défaut, **FastAPI** analyse le corps d’une requête comme JSON uniquement lorsque l’en-tête `Content-Type` indique du JSON, par exemple `application/json`.

/// warning | Le type `Json` de Pydantic

Évitez d’utiliser le type `Json` de Pydantic pour les données de requête.

Pour un corps de requête JSON, déclarez directement le type attendu, par exemple `Item`. N’enveloppez pas le type du corps dans le type `Json[Item]` de Pydantic.

Ce type demande à Pydantic de décoder du JSON à partir d’une chaîne de caractères ou d’octets pendant la validation. Un endpoint déclaré de cette manière peut accepter du JSON envoyé en tant que `text/plain`, même avec `strict_content_type=True`.

Un navigateur peut envoyer une requête en texte brut vers une autre origine sans pré-vérification CORS (preflight). L’endpoint peut modifier l’état même si le navigateur empêche la page à l’origine de l’envoi de lire la réponse.

///

## Risque CSRF { #csrf-risk }

La vérification stricte du Content-Type aide à protéger les endpoints JSON contre les **attaques de Cross-Site Request Forgery (CSRF)** lorsqu’une application s’exécute sur `localhost` ou sur un réseau interne et fait confiance aux requêtes provenant de ce réseau sans authentification.

## Exemple d’attaque { #example-attack }

Imaginez que vous mettiez au point un moyen d’exécuter un agent IA local.

Il expose une API à l’adresse

```
http://localhost:8000/v1/agents/multivac
```

Il y a aussi un frontend à l’adresse

```
http://localhost:8000
```

/// tip | Astuce

Notez qu’ils ont le même hôte.

///

Vous pouvez alors, via le frontend, amener l’agent IA à effectuer des actions en votre nom.

Comme il s’exécute **localement**, et non sur l’Internet ouvert, vous décidez de **ne mettre en place aucun mécanisme d’authentification**, en vous fiant simplement à l’accès au réseau local.

Un de vos utilisateurs pourrait alors l’installer et l’exécuter localement.

Il pourrait ensuite ouvrir un site malveillant, par exemple quelque chose comme

```
https://evilhackers.example.com
```

Et ce site malveillant envoie des requêtes en utilisant `fetch()` avec un corps `Blob` vers l’API locale à l’adresse

```
http://localhost:8000/v1/agents/multivac
```

Dans cet exemple, la requête ne contient ni en-tête `Content-Type` ni autres en-têtes qui déclencheraient une pré-vérification CORS (preflight). L’API locale accepte les requêtes sans informations d’authentification parce qu’elle fait confiance à l’accès depuis le réseau local.

Le site malveillant pourrait alors amener l’agent IA local à envoyer des messages en colère à l’ancien patron de l’utilisateur ... ou pire. 😅

## Internet ouvert { #open-internet }

Si votre application est exposée sur l’Internet ouvert, vous ne « ferez pas confiance au réseau » et ne laisserez pas n’importe qui envoyer des requêtes privilégiées sans authentification.

Des attaquants pourraient simplement exécuter un script pour envoyer des requêtes à votre API, sans interaction avec le navigateur ; vous sécurisez donc probablement déjà tout endpoint privilégié.

L’exemple ci-dessus repose sur le fait que le réseau local est la seule protection de l’application.

## Autoriser les requêtes sans Content-Type { #allowing-requests-without-content-type }

Si vous devez prendre en charge des clients qui n’envoient pas d’en-tête `Content-Type`, vous pouvez désactiver la vérification stricte en définissant `strict_content_type=False` :

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

Avec ce paramètre, les requêtes sans en-tête `Content-Type` verront leur corps analysé comme JSON, ce qui correspond au comportement des anciennes versions de FastAPI.

/// note | Remarque

Ce comportement et cette configuration ont été ajoutés dans FastAPI 0.132.0.

///
