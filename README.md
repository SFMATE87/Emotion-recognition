ÉRZELEM FELISMERŐ PROJEKT
===================================================================================================================

LEÍRÁS
======
Ez a projekt egy Python alapú alkalmazás, amely a számítógép webkameráját használja az emberi arcok észlelésére, és valós időben elemzi az alany érzelmeit. A rendszer a DeepFace könyvtárat emzéshez, és az OpenCV-t a képfeldolgozáshoz használja.

FUNKCIÓK
========
- Arcérzékelés: Automatikusan megtalálja az arcot a videóképen.
- Érzelemfelismerés: 7 alapvető érzelmet különböztet meg (düh, boldogság, szomorúság, semleges, meglepetés, félelem, undor).
- Vizuális visszajelzés: Az érzelmekhez különböző színű kereteket és feliratokat rendel a könnyebb átláthatóság érdekében.
- Hibatűrés: Kezeli, ha nincs arc a képen, vagy ha a kép túl homályos az elemzéshez.

ELŐFELTÉTELEK
=============
- Python telepítése (3.10 vagy 3.11 használata az ajánlott)
- Működő webkamera

TELEPÍTÉS
=========
1. Nyisd meg a parancssort a projekt mappájában.
2. Telepítsd a szükséges csomagokat az alábbi paranccsal:
   
    pip install -r requirements.txt
    VAGY (ha nem működik)
    pip install numpy opencv-python deepface tf-keras tensorflow

HASZNÁLAT
=========
- Indítás: A program indításához futtasd a következő parancsot:

   python main.py

- Kilépés: A program futása közben kattints a videó ablakra, majd nyomd meg a 'q' billentyűt a leállításhoz.

===================================================================================================================
FONTOS MEGJEGYZÉSEK:
- Az első indításkor a DeepFace letölti a szükséges mesterséges intelligencia modelleket (ezek szükségesek a program futtatásához). Ez eltarthat néhány percig!
- Győződj meg arról hogy a készüléken működő kamera van és ez be van kapcsolva.
- Győződj meg arról hogy megfelelő az arcod megvilágítása (jól látható és egyenletesen világított).
- A program leállításához kattints a videó ablakra, majd nyomd meg a 'q' billentyűt.

===================================================================================================================

Késztítette: Simon-Fiala Máté Tibor