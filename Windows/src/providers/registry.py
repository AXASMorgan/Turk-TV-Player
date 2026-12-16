"""Provider kayıt sistemi."""
from typing import Dict, Type
from src.providers.base import ChannelProvider
from src.providers.trt import TRT1Provider
from src.providers.atv import ATVProvider
from src.providers.showtv import ShowTVProvider
from src.providers.startv import StarTVProvider
from src.providers.kanald import KanalDProvider
from src.providers.nowtv import NowTVProvider
from src.providers.trthaber import TRTHaberProvider
from src.providers.trtspor import TRTSporProvider
from src.providers.trt2 import TRT2Provider
from src.providers.trtcocuk import TRTCocukProvider
from src.providers.trtbelgesel import TRTBelgeselProvider
from src.providers.trtmuzik import TRTMuzikProvider
from src.providers.trtavaz import TRTAvazProvider
from src.providers.trtkurdi import TRTKurdiProvider
from src.providers.trtworld import TRTWorldProvider
from src.providers.trtturk import TRTTurkProvider
from src.providers.trteba import TRTEBAProvider
from src.providers.tv8 import TV8Provider
from src.providers.kanal7 import Kanal7Provider
from src.providers.beyaztv import BeyazTVProvider
from src.providers.teve2 import Teve2Provider
from src.providers.tv100 import TV100Provider
from src.providers.a2 import A2Provider
from src.providers.ntv import NTVProvider
from src.providers.haberturk import HaberturkProvider
from src.providers.tgrthaber import TGRTHaberProvider
from src.providers.aspor import ASporProvider
from src.providers.htspor import HTSporProvider
from src.providers.fbtv import FBTVProvider
from src.providers.rizeturk import RizeTurkProvider
from src.providers.trtarabi import TrtarabiProvider
from src.providers.tv85 import Tv85Provider
from src.providers.tv24 import Tv24Provider
from src.providers.halktv import HalktvProvider
from src.providers.sozcutv import SozcutvProvider
from src.providers.bloomberght import BloomberghtProvider
from src.providers.tgrtbelgesel import TgrtbelgeselProvider
from src.providers.dmax import DmaxProvider
from src.providers.minikago import MinikagoProvider
from src.providers.minikacocuk import MinikacocukProvider
from src.providers.kralpoptv import KralpoptvProvider
from src.providers.lalegultv import LalegultvProvider
from src.providers.meltemtv import MeltemtvProvider
from src.providers.ilketv import IlketvProvider
from src.providers.meclistv import MeclistvProvider
from src.providers.kanal7avrupa import Kanal7avrupaProvider
from src.providers.dosttv import DosttvProvider
from src.providers.kanal34 import Kanal34Provider
from src.providers.kanal58 import Kanal58Provider
from src.providers.trtebaortaokul import TrtebaortaokulProvider

PROVIDERS: Dict[str, Type[ChannelProvider]] = {
    TRT1Provider.key: TRT1Provider,
    ATVProvider.key: ATVProvider,
    ShowTVProvider.key: ShowTVProvider,
    StarTVProvider.key: StarTVProvider,
    KanalDProvider.key: KanalDProvider,
    NowTVProvider.key: NowTVProvider,
    TRTHaberProvider.key: TRTHaberProvider,
    TRTSporProvider.key: TRTSporProvider,
    "trt2": TRT2Provider,
    "trtcocuk": TRTCocukProvider,
    "trtbelgesel": TRTBelgeselProvider,
    "trtmuzik": TRTMuzikProvider,
    "trtavaz": TRTAvazProvider,
    "trtkurdi": TRTKurdiProvider,
    "trtworld": TRTWorldProvider,
    "trtturk": TRTTurkProvider,
    "trteba": TRTEBAProvider,
    "tv8": TV8Provider,
    "kanal7": Kanal7Provider,
    "beyaztv": BeyazTVProvider,
    "teve2": Teve2Provider,
    "tv100": TV100Provider,
    "a2": A2Provider,
    "ntv": NTVProvider,
    "haberturk": HaberturkProvider,
    "tgrthaber": TGRTHaberProvider,
    "aspor": ASporProvider,
    "htspor": HTSporProvider,
    "fbtv": FBTVProvider,
    "rizeturk": RizeTurkProvider,
    "trtarabi": TrtarabiProvider,
    "tv85": Tv85Provider,
    "tv24": Tv24Provider,
    "halktv": HalktvProvider,
    "sozcutv": SozcutvProvider,
    "bloomberght": BloomberghtProvider,
    "tgrtbelgesel": TgrtbelgeselProvider,
    "dmax": DmaxProvider,
    "minikago": MinikagoProvider,
    "minikacocuk": MinikacocukProvider,
    "kralpoptv": KralpoptvProvider,
    "lalegultv": LalegultvProvider,
    "meltemtv": MeltemtvProvider,
    "ilketv": IlketvProvider,
    "meclistv": MeclistvProvider,
    "kanal7avrupa": Kanal7avrupaProvider,
    "dosttv": DosttvProvider,
    "kanal34": Kanal34Provider,
    "kanal58": Kanal58Provider,
    "trtebaortaokul": TrtebaortaokulProvider,
}


def get_provider(key: str) -> ChannelProvider | None:
    cls = PROVIDERS.get(key)
    return cls() if cls else None


def list_providers() -> list[Type[ChannelProvider]]:
    return list(PROVIDERS.values())
