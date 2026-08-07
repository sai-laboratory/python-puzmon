from enum import Enum

class Element(Enum):
    FIRE  = ('火', '$', 31, 1)
    WATER = ('水', '~', 36, 6)
    SOIL  = ('土', '#', 33, 3)
    WIND  = ('風', '@', 32, 2)
    LIFE  = ('命', '&', 35, 5)
    VOID  = ('無', ' ', 37, 7)

    def __init__(self, label: str, symbol: str, color_code:int, bgcolor_code:int):
        self.label = label
        self.symbol = symbol
        self.color_code = color_code
        self.bgcolor_code = bgcolor_code

    def get_effectiveness(atacker, target: Element) -> float:
        EFFECTIVENESS_MAP: dict[tuple[Element, Element], float] = {
            (Element.FIRE, Element.WIND): 2.0,
            (Element.WIND, Element.SOIL): 2.0,
            (Element.SOIL, Element.WATER): 2.0,
            (Element.WATER, Element.FIRE): 2.0,

            (Element.FIRE, Element.WATER): 0.5,
            (Element.WATER, Element.SOIL): 0.5,
            (Element.SOIL, Element.WIND): 0.5,
            (Element.WIND, Element.FIRE): 0.5,
        }
        return EFFECTIVENESS_MAP.get((atacker, target), 1.0)

GEM_ELEMENTS = [
    Element.FIRE,
    Element.WIND,
    Element.SOIL,
    Element.WATER,
    Element.LIFE,
]