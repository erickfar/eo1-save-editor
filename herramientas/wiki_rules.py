# -*- coding: utf-8 -*-
"""Restricciones de clase por objeto, segun las guias de Etrian Odyssey.

Fuente: etrian.fandom.com (paginas de armas y armaduras de EO1). Cada entrada es
nombre en ingles -> letras de clase:
    L Landsknecht, S Survivalist, P Protector, D Dark Hunter, R Ronin,
    M Medic, A Alchemist, T Troubadour, H Hexer
"""
LETRAS = {"L": 0, "S": 1, "P": 2, "D": 3, "R": 4, "M": 5, "A": 6, "T": 7, "H": 8}

REGLAS = {
    # ---------------------------------------------------------------- espadas
    "Shinryuu": "LSPDMATRH", "Duergar": "LPD", "Flamberge": "LPD", "Pattisa": "LPD",
    "Epee": "LPDTR", "Last Estoc": "LPDTR", "Steelsword": "LPDTR", "Executor": "LPDTR",
    "Katzbalger": "LPDTR", "Claymore": "LPDTR", "Viking": "LPDTR", "Shamshir": "LPDTR",
    "Rapier": "LPDTR", "Broadsword": "LPDTR", "Boar Spear": "LPDTR", "Shortsword": "LPDTR",
    "Dagger": "LPDTR", "Scramasax": "LPDTR", "Knife": "LSPDMATRH", "Dragonbane": "LSPDMATRH",
    # ---------------------------------------------------------------- bastones
    "Sage Wand": "MATH", "Arcana Rod": "MATH", "Warhammer": "MATH", "Mystic Rod": "MATH",
    "Godendag": "MATH", "Luck Staff": "MATH", "War Mace": "MATH", "Gem Staff": "MATH",
    "Bone Flail": "MATH", "Down Staff": "MATH", "Bone Mace": "MATH", "Bone Staff": "MATH",
    "Staff": "MATH", "Wand": "MATH",
    # ---------------------------------------------------------------- hachas
    "Flame Axe": "L", "Meteor Axe": "L", "Fasces Axe": "L", "Bhuj": "L", "Francisca": "L",
    "Labyris": "L", "Breaker": "L", "Halberd": "L", "Bardiche": "L", "Great Axe": "L",
    "Tabar": "L", "Biliomg": "L", "Battle Axe": "L", "Broadaxe": "L", "Celtis": "L",
    "Hand Axe": "L", "Bone Axe": "L", "Hatchet": "L",
    # ---------------------------------------------------------------- katanas
    "Masamune": "R", "Hisamemaru": "R", "Hachi": "R", "Kuzunosada": "R", "Zanmatou": "R",
    "Shida": "R", "Kogarasu": "R", "Ohdachi": "R", "Uchigatana": "R", "Wakizashi": "R",
    # ---------------------------------------------------------------- arcos
    "Arc Drawer": "ST", "Zamiel Bow": "ST", "Failnaught": "ST", "Arbalest": "ST",
    "War Bow": "ST", "Shidgedou": "ST", "Heaven Bow": "ST", "Vine Bow": "ST",
    "Fin Bow": "ST", "Hunter Bow": "ST", "Self Bow": "ST", "Hindi": "ST",
    "Long Bow": "ST", "Hard Sling": "ST", "Beast Bow": "ST", "Short Bow": "ST",
    "Enamel Bow": "ST", "Wood Bow": "ST",
    # ---------------------------------------------------------------- latigos
    "Volt Whip": "D", "Thorn Whip": "D", "Dominator": "D", "Tormentor": "D",
    "Dead Whip": "D", "Knout": "D", "Nine Tails": "D", "Blade Whip": "D",
    "Sting Whip": "D", "Shred Whip": "D", "Wind Whip": "D", "Gum Whip": "D",
    "Toxic Whip": "D", "Edge Whip": "D", "Nail Whip": "D", "Vine Whip": "D",
    "Bullwhip": "D", "Fang Whip": "D", "Light Whip": "D",
    # ---------------------------------------------------------------- cuerpo
    "Dino Plate": "MAH", "Demon Mail": "L", "Sylpheed": "S", "Holy Armor": "P",
    "Ghost Vest": "D", "Mobius Alb": "A", "Angel Robe": "M", "Fairy Mail": "T",
    "Ruby Mail": "R", "Hex Mantle": "H", "Moss Coat": "LSPDMATRH",
    "Flame Coat": "LSPDMATRH", "Frost Coat": "LSPDMATRH", "Volt Coat": "LSPDMATRH",
    "Jazeraint": "LSPDTR", "Wyvernmail": "LP", "Azure Coat": "SDMATRH", "Composite": "LP",
    "Blood Coat": "LSPDMATRH", "Blood Mail": "LSPDTR", "Rune Tunic": "SDMATRH",
    "Lycoris": "SDMATRH", "Ebon Plate": "LP", "Demon Coat": "LSPDTR", "Rune Tweed": "MAH",
    "Brigandine": "LSPDTR", "Dark Tunic": "SDMATRH", "7 Doublet": "SDMATRH",
    "Plate Mail": "LP", "Surcoat": "LSPDMATRH", "Tiger Coat": "LSPDTR",
    "Full Armor": "LSPDTR", "Fairy Robe": "MAH", "Cotardie": "SDMATRH", "Hauberk": "MAH",
    "Stud Vest": "LSPDTR", "Fancy Coat": "MAH", "Oak Jacket": "SDMATRH", "Ring Mail": "LP",
    "Wing Coat": "LSPDMATRH", "Iron Plate": "LSPDTR", "Leaf Tunic": "SDMATRH",
    "Chain Mail": "LSPDTR", "Petal Coat": "MAH", "Briault": "SDMATRH", "Doublet": "SDMATRH",
    "Plate": "LP", "Buffcoat": "LSPDMATRH", "Hide Armor": "LSPDTR", "Hide Vest": "SDMATRH",
    "Jerkin": "LSPDTR", "Leaf Coat": "MAH", "Tweed": "LSPDMATRH",
    # ---------------------------------------------------------------- escudos
    "Pain Aspis": "LP", "Holy Aspis": "P", "Halo Aspis": "LP", "King Aspis": "LSPDT",
    "Body Aspis": "LP", "Moon Aspis": "LP", "Ebon Aspis": "LSPDT", "Gum Aspis": "LSPDT",
    "Heat Aspis": "LP", "Oval Aspis": "LSPDT", "Aspis": "P", "Hide Aspis": "LSPDT",
    "Targe": "LSPDMATRH",
    # ---------------------------------------------------------------- cascos
    "Angel Helm": "M", "Blood Helm": "LSPDTR", "Circlet": "MAH", "Tiger Cap": "LSPDTR",
    "Scale Cap": "LSPDMATRH", "Sandy Pin": "MAH", "Scale Helm": "LSPDTR", "Gum Helm": "MAH",
    "Chain Helm": "LSPDTR", "Plumed Hat": "MAH", "Hide Hat": "LSPDTR", "Hairpin": "LSPDMATRH",
    # ---------------------------------------------------------------- guantes
    "Brave Gage": "L", "Ebon Glove": "D", "Athanor": "A", "Ruby Gage": "R",
    "Toxic Gage": "LSPDTR", "Blood Gage": "LSPDTR", "Rune Glove": "MAH",
    "Tiger Hand": "LSPDTR", "Sand Glove": "MAH", "Bear Glove": "LSPDMATRH",
    "Fang Glove": "LSPDTR", "Gum Glove": "MAH", "Iron Glove": "LSPDTR",
    "Down Glove": "MAH", "Hide Glove": "LSPDTR", "Knit Glove": "LSPDMATRH",
    # ---------------------------------------------------------------- botas
    "Speed Boot": "S", "Dyed Boot": "LSPDTR", "Fur Boot": "MAH", "Flame Boot": "SDMATRH",
    "Tiger Boot": "LSPDTR", "Fairy Boot": "MAH", "Scale Boot": "LSPDTR", "Moccasins": "MAH",
    "Chain Boot": "LSPDTR", "Plume Boot": "MAH", "Hide Boot": "LSPDTR",
    "Leaf Boot": "LSPDMATRH",
}


def clases(letras):
    return frozenset(LETRAS[c] for c in letras if c in LETRAS)
