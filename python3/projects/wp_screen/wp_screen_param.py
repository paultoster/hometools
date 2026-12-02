
class Param:
    INI_DICT_PROOF_LISTE = [("store_path", "str"),
                            ("katalog_liste_file_name", "str", "str", "katalog_liste"),
                            ("katalog_gruppe_isin_dict_pre_file_name", "str", "str", "katalog_gruppe_isin_dict_"),
                            ("sigset_liste_file_name", "str", "str", "sigset_liste"),
                            ("sigset_dict_pre_file_name", "str", "str", "sigset_dict_"),
                            ("tab_liste_file_name", "str", "str", "tab_liste"),
                            ("tab_dict_pre_file_name", "str", "str", "tab_dict_"),
                            ("scre_liste_file_name", "str", "str", "scre_liste"),
                            ("scre_dict_pre_file_name", "str", "str", "scre_dict_"),
                            ("scre_dataclass_pre_file_name", "str", "str", "scre_dataclass_"),
                            ("plotdef_liste_file_name", "str", "str", "plotdef_liste"),
                            ("plotdef_dict_pre_file_name", "str", "str", "plotdef_dict_"),
                            ("ezbzins_dataclass_file_name", "str", "str", "ezbzins_dataclass"),
                            ("hilfe_text_filename", "str", "str", "screen_hilfe_text.txt"),
                            ("active_screen_dict_filename", "str", "str", "active_katalog_depot_data")
                            ]

    LOG_SCREEN_OUT = 1

    SIG_NULL    = "0"
    SIG_COMMENT = "#"
    SIG_KURS    = "kurs"
    SIG_CLOSE   = "close"
    SIG_OPEN    = "open"
    SIG_HIGH    = "high"
    SIG_LOW     = "low"
    SIG_VOLUME  = "volume"
    SIG_DATUM = "datum"
    SIG_2PAR_NP_OBJ  = "np_obj"
    SIG_2PAR_LINGRAD = "lingrad"
    SIG_2PAR_SMA = "sma"
    SIG_2PAR_EMA = "ema"
    SIG_2PAR_MAX = "max"
    SIG_2PAR_MIN = "min"
    SIG_2PAR_PERFORMANCE = "performance"
    SIG_2PAR_LOGPERFORMANCE = "logperformance"
    SIG_2PAR_ADD = "add"
    SIG_2PAR_GRAD = "grad"
    SIG_3PAR_FILTFILT = "filtfilt"
    SIG_3PAR_VERGLEICH = "vergleich"
    SIG_3PAR_MULTIPLY = "multiply"
    SIG_NPAR_BEDINGUNG = "bedingung"
    SIG_NPAR_BEDINGUNGNAND = "bedingungnand"
    SIG_NPAR_BEDINGUNGOR = "bedingungor"
    SIG_NPAR_MINDISTGMMA = "mindistgmma"


    SIG_TYPE_NULL    = 0
    SIG_TYPE_COMMENT = 1
    SIG_TYPE_KURS    = 2
    SIG_TYPE_CLOSE   = 3
    SIG_TYPE_OPEN    = 4
    SIG_TYPE_HIGH    = 5
    SIG_TYPE_LOW     = 6
    SIG_TYPE_VOLUME  = 7
    SIG_TYPE_DATUM = 8
    SIG_TYPE_INIDICE  = 9
    SIG_TYPE_2PAR_NP_OBJ  = 10
    SIG_TYPE_2PAR_LINGRAD = 11
    SIG_TYPE_2PAR_SMA = 12
    SIG_TYPE_2PAR_EMA = 13
    SIG_TYPE_2PAR_MAX = 14
    SIG_TYPE_2PAR_MIN = 15
    SIG_TYPE_2PAR_PERFORMANCE = 16
    SIG_TYPE_2PAR_LOGPERFORMANCE = 17
    SIG_TYPE_2PAR_ADD = 18
    SIG_TYPE_2PAR_GRAD = 19
    SIG_TYPE_3PAR_VERGLEICH = 20
    SIG_TYPE_3PAR_MULTIPLY = 21
    SIG_TYPE_3PAR_FILTFILT = 22
    SIG_TYPE_NPAR_BEDINGUNG = 23
    SIG_TYPE_NPAR_BEDINGUNGNAND = 24
    SIG_TYPE_NPAR_BEDINGUNGOR = 25
    SIG_TYPE_NPAR_MINDISTGMMA = 26

    SIG_STORE_DATUM = "Datum"
    SIG_STORE_GRAD  = "grad"

    SIG_ANZAHL_HANDELSTAGE_PRO_JAHR = 252

    SIG_STORE_LINGRAD_N = "n"
    SIG_STORE_LINGRAD_Y0 = "y0"
    SIG_STORE_LINGRAD_Y1 = "y1"

    TAB_SPEZ_GT = ">"
    TAB_SPEZ_LT = "<"
    TAB_SPEZ_GE = ">="
    TAB_SPEZ_LE = "<="
    TAB_SPEZ_EQ = "=="
    TAB_SPEZ_NEQ = "!="

    TAB_SEC_BI = "bi"  # basict info
    TAB_SEC_SIG = "sig" # signal von sigset
    TAB_SEC_SONDER = "sonder"
    TAB_SEC_TABRANKMIN = "tabrankmin"
    TAB_SEC_TABRANKMAX = "tabrankmax"
    TAB_NAME_GRUPPE = "gruppe"
    TAB_NAME_ACTIVE_DEPOT = "active_depot"
    TAB_FMT_STR = "str"
    TAB_FMT_INT = "int"
    TAB_FMT_FLOAT = "float"
    TAB_FMT_PERCENT = "%"
    TAB_FMT_EUROSTRK = "euroStrK"
    TAB_FMT_DATSTRP = "datStrP"
    TAB_FMT_SPEZ = "spez"
    TAB_FMT_FLOAT_SEP = "."
    TAB_FMT_PERCENT_SEP = "."
    TAB_FMT_SPEZ_BRACKET_OPEN = "["
    TAB_FMT_SPEZ_BRACKET_CLOSE = "]"
    TAB_FMT_SPEZ_SEP = ";"
    TAB_FMT_SPEZ_COMMAND_SEP = ":"

    TAB_COLOR_WHITE = "white"
    TAB_COLOR_BLACK = "black"
    TAB_COLOR_RED = "red"
    TAB_COLOR_GREEN = "green"
    TAB_COLOR_YELLOW = "yellow"
    TAB_COLOR_BLUE = "blue"
    TAB_COLOR_MAGENTA = "magenta"
    TAB_COLOR_CYAN = "cyan"
    TAB_COLOR_GRAY = "gray"
    TAB_COLOR_BROWN = "brown"
    TAB_COLOR_ORANGE = "orange"
    TAB_COLOR_AZURE = "azure"
    TAB_COLOR_GREENYELLOW = "greenyellow"
    TAB_COLOR_GOLD = "gold"
    TAB_COLOR_INDIANRED = "indianred"
    TAB_COLOR_SALMON = "salmon"
    TAB_COLOR_CORAL ="coral"
    TAB_COLOR_STEELBLUE1 = "SteelBlue1"
    TAB_COLOR_LEMONCHIFFON1 = "LemonChiffon1"
    TAB_COLOR_SNOW3 = "snow3"
    TAB_COLOR_PEACHPUFF = "PeachPuff"

    TAB_COLOR_LISTE = [TAB_COLOR_WHITE,
                       TAB_COLOR_BLACK,
                       TAB_COLOR_RED,
                       TAB_COLOR_GREEN,
                       TAB_COLOR_YELLOW,
                       TAB_COLOR_BLUE,
                       TAB_COLOR_MAGENTA,
                       TAB_COLOR_CYAN,
                       TAB_COLOR_GRAY,
                       TAB_COLOR_BROWN,
                       TAB_COLOR_ORANGE,
                       TAB_COLOR_AZURE,
                       TAB_COLOR_GREENYELLOW,
                       TAB_COLOR_GOLD,
                       TAB_COLOR_INDIANRED,
                       TAB_COLOR_SALMON,
                       TAB_COLOR_CORAL,
                       TAB_COLOR_STEELBLUE1,
                       TAB_COLOR_LEMONCHIFFON1,
                       TAB_COLOR_SNOW3,
                       TAB_COLOR_PEACHPUFF
                       ]

    TAB_COLOR_SPEZ = "spez"
    TAB_COLOR_SPEZ_BRACKET_OPEN = "["
    TAB_COLOR_SPEZ_BRACKET_CLOSE = "]"
    TAB_COLOR_SPEZ_SEP = ";"
    TAB_COLOR_SPEZ_COMMAND_SEP = ":"

    SCRE_KATALOG = "katalog"
    SCRE_SIGSET  = "sigset"
    SCRE_TAB     = "tab"
    SCRE_PLOTDEF = "plotdef"





#end def