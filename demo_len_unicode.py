# -*- coding: utf-8 -*-
"""
Demostración práctica de len() con Unicode:
- Acentos compuestos vs precompuestos
- Emojis (ZWJ, modificadores, banderas)
- Diferencia entre len(str) y len(bytes) en UTF-8
- Efecto de strip() y saltos de línea
"""
import unicodedata


def codepoints(s: str) -> list[str]:
    """Devuelve los code points en formato U+XXXX."""
    return [f"U+{ord(c):04X}" for c in s]


def show(s: str, label: str = "") -> None:
    print(f"\n--- {label or 'caso'} ---")
    print(f"texto           : {s!r}")
    print(f"len(str)        : {len(s)}")  # cuenta code points
    b = s.encode("utf-8")
    print(f"utf-8 bytes len : {len(b)}")  # bytes reales de almacenamiento/transmisión
    print(f"utf-8 bytes     : {b}")
    print(f"code points     : {codepoints(s)}")


def main() -> None:
    # 1) Básicos: espacios y salto de línea cuentan
    show("Hola", "Basico: 'Hola'")
    show("Hola ", "Con espacio al final")
    show("Línea\nnueva", "Con salto de linea (\\n)")

    # 2) Acentos: mismo aspecto visual, distintas representaciones
    s_pre = "á"           # precompuesto U+00E1
    s_decomp = "a\u0301"  # 'a' + acento combinante U+0301

    show(s_pre, "Acento precompuesto: 'á'")
    show(s_decomp, "Acento combinante: 'a' + '\\u0301'")

    print("\n¿Son iguales tal cual?          :", s_pre == s_decomp)
    print("Normalizando NFD ambos (descomp):",
          unicodedata.normalize("NFD", s_pre) == unicodedata.normalize("NFD", s_decomp))
    print("Normalizando NFC ambos (compone):",
          unicodedata.normalize("NFC", s_pre) == unicodedata.normalize("NFC", s_decomp))

    # 3) Emojis: ZWJ, modificadores de tono de piel, banderas (indicadores regionales)
    e_zwj = "👩‍🚀"   # mujer + ZWJ + cohete → se ve como un solo pictograma
    e_tone = "👩🏽"   # mujer + modificador de tono de piel
    e_flag = "🇦🇷"    # bandera AR: dos code points (indicadores regionales)

    show(e_zwj, "Emoji ZWJ (mujer astronauta)")
    show(e_tone, "Emoji con tono de piel")
    show(e_flag, "Bandera (Argentina)")

    # 4) strip(): recorta bordes
    s_ws = "   hola  "
    show(s_ws, "Con espacios alrededor")
    show(s_ws.strip(), "Después de strip()")

    # 5) Nota: len() cuenta code points; no es un conteo de “grafemas”
    print(
        "\nNota: len() cuenta code points Unicode, no 'grafemas' visuales.\n"
        "Un emoji o una letra con acento combinante pueden ocupar varios code points.\n"
        "Para comparar visualmente, suele ayudar normalizar con unicodedata.normalize('NFC', s)."
    )


if __name__ == "__main__":
    main()
# vim: set ft=python ts=4 sw=4 sts=4 et:    
