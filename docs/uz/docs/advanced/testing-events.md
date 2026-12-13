# Hodisalarni test qiliş: lifespan, startup va shutdown { #testing-events-lifespan-and-startup-shutdown }

Testlarda `lifespan` kodi ham bajarilişi uçun `TestClient` ni `with` bloki içida işlatişingiz mumkin:

{* ../../docs_src/app_testing/tutorial004.py hl[9:15,18,27:28,30:32,41:43] *}


Batafsil ma’lumot [Starlette rasmiy hujjatlarining testda lifespan ni işga tuşiriş bölimida](https://starlette.dev/lifespan/#running-lifespan-in-tests) berilgan.

Eski `startup` va `shutdown` hodisalari bilan işlasangiz, `TestClient` ni quyidagiça qöllang:

{* ../../docs_src/app_testing/tutorial003.py hl[9:12,20:24] *}
