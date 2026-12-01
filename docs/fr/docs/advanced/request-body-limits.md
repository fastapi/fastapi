# Limites du corps de la requête { #request-body-limits }

Imaginez que votre application reçoit de petites requêtes JSON, mais que vous souhaitez aussi permettre aux utilisateurs de téléverser des fichiers plus volumineux.

Vous pouvez définir `max_body_size` en octets lors de la création de votre application `FastAPI`. Vous pouvez ensuite définir une limite différente pour un `APIRouter` ou pour un seul *chemin d'accès*.

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items` utilise la limite de l'application de 1 Mio (`1024 * 1024` octets).
* `POST /uploads/` utilise la limite du routeur de 100 Mio.
* `POST /uploads/small` possède sa propre limite de 10 Mio.

## Qu'est-ce qui est comptabilisé dans la limite ? { #what-counts-toward-the-limit }

La limite s'applique à **l'ensemble du corps de la requête**. Si vous téléversez deux fichiers dans la même requête, les deux fichiers, les éventuels champs de formulaire et les octets utilisés pour encoder le formulaire multipart sont tous comptabilisés dans cette même limite. L'URL et les en-têtes de la requête ne font pas partie du corps.

**FastAPI** compte les octets qu'il lit, même si le client envoie le corps par morceaux sans en-tête `Content-Length`. Si une lecture dépasse la limite, FastAPI arrête la lecture et renvoie une réponse HTTP **413 Content Too Large** si l'envoi de la réponse n'a pas encore commencé.

Si votre *chemin d'accès* lit lui-même le corps, il peut commencer à s'exécuter avant que FastAPI ne connaisse la taille totale. Par exemple, si vous téléversez un fichier en streaming vers un fichier temporaire, terminez sa lecture avant de publier le fichier.

Avec [`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile), un fichier peut passer de la mémoire au disque à mesure que sa taille augmente. Son contenu reste comptabilisé dans la même limite.

## Définir une valeur par défaut pour un routeur { #set-a-default-for-a-router }

Vous pouvez également passer `max_body_size` à `include_router()`. Le routeur inclus utilise cette valeur par défaut, sauf s'il déclare sa propre limite. Un *chemin d'accès* peut toujours déclarer sa propre limite, plus petite ou plus grande.

Si vous laissez `max_body_size` à sa valeur par défaut, `None`, il hérite de la limite du routeur ou de l'application qui le contient. Les applications montées héritent de la limite de l'application parente de la même manière. Si vous ne définissez aucune limite, FastAPI ne limite pas la taille du corps. Utilisez un entier positif pour le nombre d'octets, ou `0` pour n'autoriser qu'un corps vide.

/// note | Middleware qui lit le corps

Si votre middleware lit le corps avant que FastAPI ne sélectionne un *chemin d'accès*, la limite de l'application s'applique à cette lecture. Dans l'exemple ci-dessus, un middleware qui appelle `await request.body()` rejetterait un téléversement de 2 Mio avant qu'il n'atteigne le routeur qui autorise 100 Mio.

Si le middleware transmet la requête à une application montée, la limite de cette application s'applique également aux octets déjà lus.

Si votre middleware doit lire ces téléversements, définissez une limite suffisamment élevée pour l'application et des limites plus petites sur les *chemins d'accès* qui en ont besoin.

///

## Définir des limites pour les champs de formulaire et les fichiers { #set-limits-for-form-fields-and-files }

Vous pouvez définir des limites pour les champs de formulaire et les fichiers dans la configuration `form_limits`.

Chaque paramètre est hérité indépendamment : vous pouvez donc redéfinir uniquement les limites dont vous avez besoin au niveau de l'application, d'un routeur, dans `include_router()` ou sur un seul *chemin d'accès*.

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields` définit le nombre maximal de champs de texte. La valeur par défaut est de 1 000.
* `max_files` définit le nombre maximal de fichiers dans un formulaire multipart. La valeur par défaut est de 1 000.
* `max_part_size` définit la taille maximale en octets de chaque champ de texte. La valeur par défaut est de 1 Mio. Pour les formulaires encodés en URL, Starlette comptabilise ensemble le nom et la valeur encodés.

FastAPI transmet ces paramètres à Starlette lorsqu'il analyse une requête pour un paramètre `Form`, `File` ou `UploadFile`, y compris les paramètres des dépendances. Le dépassement d'une limite de l'analyseur renvoie une réponse HTTP 400. Utilisez `max_body_size` pour limiter l'ensemble de la requête, y compris le contenu des fichiers téléversés.

Si vous analysez vous-même un formulaire, passez vos limites au premier appel à `request.form()`. Starlette met en cache le formulaire analysé sur cette requête.
