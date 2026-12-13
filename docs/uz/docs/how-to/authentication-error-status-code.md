# Authentication xatosida avvalgi 403 status code ni qaytariş { #use-old-403-authentication-error-status-codes }

FastAPI ning `0.122.0` dan oldingi versiyalarida içki xavfsizlik vositalari authentication muvaffaqiyatsiz tugaganda clientga `403 Forbidden` qaytarar edi.

FastAPI `0.122.0` dan boşlab bu holatga mosroq `401 Unauthorized` va tegişli `WWW-Authenticate` header qaytaradi. Bu HTTP spetsifikatsiyalariga mos keladi: [RFC 7235](https://datatracker.ietf.org/doc/html/rfc7235#section-3.1), [RFC 9110](https://datatracker.ietf.org/doc/html/rfc9110#name-401-unauthorized).

Clientlaringiz eski javobga tayansa, xavfsizlik classlaringizda `make_not_authenticated_error` methodini qayta belgilab, ilgarigi holatni tiklaşingiz mumkin.

Masalan, `HTTPBearer` dan meros oladigan class yaratib, standart `401 Unauthorized` örniga `403 Forbidden` qaytaring:

{* ../../docs_src/authentication_error_status_code/tutorial001.py hl[9:13] *}

/// tip | Maslahat

Funksiya exception obyektini qaytaradi. Exception ni kötaradigan kod FastAPI ning içki qismida joylaşgan.

///
