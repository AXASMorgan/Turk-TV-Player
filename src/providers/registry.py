"""Provider kayıt sistemi."""
from typing import Dict, Type

from src.providers.a2 import A2Provider
from src.providers.aspor import ASporProvider
from src.providers.atv import ATVProvider
from src.providers.base import ChannelProvider
from src.providers.beyaztv import BeyazTVProvider
from src.providers.bloomberght import BloomberghtProvider
from src.providers.dmax import DmaxProvider
from src.providers.dosttv import DosttvProvider
from src.providers.fbtv import FBTVProvider
from src.providers.haberturk import HaberturkProvider
from src.providers.halktv import HalktvProvider
from src.providers.htspor import HTSporProvider
from src.providers.ilketv import IlketvProvider
from src.providers.kanal34 import Kanal34Provider
from src.providers.kanal58 import Kanal58Provider
from src.providers.kanal7 import Kanal7Provider
from src.providers.kanal7avrupa import Kanal7avrupaProvider
from src.providers.kanald import KanalDProvider
from src.providers.kralpoptv import KralpoptvProvider
from src.providers.lalegultv import LalegultvProvider
from src.providers.meclistv import MeclistvProvider
from src.providers.meltemtv import MeltemtvProvider
from src.providers.minikacocuk import MinikacocukProvider
from src.providers.minikago import MinikagoProvider
from src.providers.nowtv import NowTVProvider
from src.providers.ntv import NTVProvider
from src.providers.rizeturk import RizeTurkProvider
from src.providers.showtv import ShowTVProvider
from src.providers.sozcutv import SozcutvProvider
from src.providers.startv import StarTVProvider
from src.providers.tgrtbelgesel import TgrtbelgeselProvider
from src.providers.tgrthaber import TGRTHaberProvider
from src.providers.trt import TRT1Provider
from src.providers.trt2 import TRT2Provider
from src.providers.trtarabi import TrtarabiProvider
from src.providers.trtavaz import TRTAvazProvider
from src.providers.trtbelgesel import TRTBelgeselProvider
from src.providers.trtcocuk import TRTCocukProvider
from src.providers.trteba import TRTEBAProvider
from src.providers.trtebaortaokul import TrtebaortaokulProvider
from src.providers.trthaber import TRTHaberProvider
from src.providers.trtkurdi import TRTKurdiProvider
from src.providers.trtmuzik import TRTMuzikProvider
from src.providers.trtspor import TRTSporProvider
from src.providers.trtturk import TRTTurkProvider
from src.providers.trtworld import TRTWorldProvider
from src.providers.tv100 import TV100Provider
from src.providers.tv24 import Tv24Provider
from src.providers.tv8 import TV8Provider
from src.providers.tv85 import Tv85Provider
from src.providers.teve2 import Teve2Provider


PROVIDERS: Dict[str, Type[ChannelProvider]] = {
    "a2": A2Provider,
    "aspor": ASporProvider,
    ATVProvider.key: ATVProvider,
    "beyaztv": BeyazTVProvider,
    "bloomberght": BloomberghtProvider,
    "dmax": DmaxProvider,
    "dosttv": DosttvProvider,
    "fbtv": FBTVProvider,
    "haberturk": HaberturkProvider,
    "halktv": HalktvProvider,
    "htspor": HTSporProvider,
    "ilketv": IlketvProvider,
    "kanal34": Kanal34Provider,
    "kanal58": Kanal58Provider,
    "kanal7": Kanal7Provider,
    "kanal7avrupa": Kanal7avrupaProvider,
    KanalDProvider.key: KanalDProvider,
    "kralpoptv": KralpoptvProvider,
    "lalegultv": LalegultvProvider,
    "meclistv": MeclistvProvider,
    "meltemtv": MeltemtvProvider,
    "minikacocuk": MinikacocukProvider,
    "minikago": MinikagoProvider,
    NowTVProvider.key: NowTVProvider,
    "ntv": NTVProvider,
    "rizeturk": RizeTurkProvider,
    ShowTVProvider.key: ShowTVProvider,
    "sozcutv": SozcutvProvider,
    StarTVProvider.key: StarTVProvider,
    "teve2": Teve2Provider,
    "tgrtbelgesel": TgrtbelgeselProvider,
    "tgrthaber": TGRTHaberProvider,
    TRT1Provider.key: TRT1Provider,
    "trt2": TRT2Provider,
    "trtarabi": TrtarabiProvider,
    "trtavaz": TRTAvazProvider,
    "trtbelgesel": TRTBelgeselProvider,
    "trtcocuk": TRTCocukProvider,
    "trteba": TRTEBAProvider,
    "trtebaortaokul": TrtebaortaokulProvider,
    "trthaber": TRTHaberProvider,
    "trtkurdi": TRTKurdiProvider,
    "trtmuzik": TRTMuzikProvider,
    "trtspor": TRTSporProvider,
    "trtturk": TRTTurkProvider,
    "trtworld": TRTWorldProvider,
    "tv100": TV100Provider,
    "tv24": Tv24Provider,
    "tv8": TV8Provider,
    "tv85": Tv85Provider,
}


def get_provider(key: str) -> ChannelProvider | None:
    cls = PROVIDERS.get(key)
    return cls() if cls else None


def list_providers() -> list[Type[ChannelProvider]]:
    return list(PROVIDERS.values())
