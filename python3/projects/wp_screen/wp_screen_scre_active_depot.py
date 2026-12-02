
import os, sys, copy, time, datetime


t_path, _ = os.path.split(__file__)
tools_path = t_path + "\\.."
if (tools_path not in sys.path):
    sys.path.append(tools_path)
# endif


# import wp_screen_scre_build_signal
# import wp_screen_scre_build_fmttab
import wp_screen.wp_screen_scre as wp_screen_scre
import wp_screen.wp_screen_scre_plot as wp_screen_scre_plot

import tools.hfkt_def as hdef
import tools.hfkt_file_path as hfp
import tools.sgui as sgui
import tools.hfkt_io as hio
# import tools.hfkt_type as htype


STATUS   = hdef.OKAY
ERRTEXT  = ""
INFOTEXT = ""


def get_status():
    global STATUS
    return STATUS
def get_errtext():
    global ERRTEXT
    return ERRTEXT
def get_infotext():
    global INFOTEXT
    return INFOTEXT
def reset_status():
    global STATUS
    global ERRTEXT
    global INFOTEXT
    STATUS = hdef.OKAY
    ERRTEXT = ""
    INFOTEXT = ""
# end def
def set_isin_dict_depot(rd,
                        scre_name,
                        isin_dict_depot):
    """
    :param rd:
    :param scre_name:
    :param isin_dict_depot:  dictionary mit key = isin und value = katalog
                               {'isin1':'depotnamea','isin2':'depotnameb',...}
    :return: (status, errtext) = wp_base_active_katalog.set_for_depot(wb_obj, depot_name, isin_dict_katalog)
    """

    (status, errtext, f_scre_dict_isin) = get_active_scre_dict(rd)
    if status != hdef.OKAY:
        return (status, errtext)

    ddict = {}
    # dict mit den neuen Werten belegen
    for isin in isin_dict_depot.keys():

        if len(isin_dict_depot[isin]):
            ddict[isin] = isin_dict_depot[isin]
        # end if
    # end for
    f_scre_dict_isin[scre_name] = ddict

    (status, errtext) = save_active_scre_dict(rd, f_scre_dict_isin)

    return (status, errtext)
# end def
def get_active_scre_dict(rd) -> (int, str, dict):
    '''

    Lese active_katalog_dict ein und gebe sie zurück

    :return: (status, errtext, active_katalog_dict) = get_active_scre_dict(wb_obj)

    active_katalog_dict : {'katalog1': {'isin1':['depot1','depot2',...], 'isin2':['depot2','depot3',...], ...},
                           'katalog2': {'isina':['depot1','depot2',...], 'isinb':['depot2','depot3',...], ...},
    '''

    file_name = os.path.join(rd.ini["store_path"],rd.ini["active_screen_dict_filename"]+ ".json")

    rd.scre["active_screen_dict_dict_jsonobj"] = hio.DataJson(file_name)

    rd.scre["active_screen_dict_dict"] = rd.scre["active_screen_dict_dict_jsonobj"].read_and_get_data()
    if rd.scre["active_screen_dict_dict_jsonobj"].get_status() == hdef.NOT_FOUND:
        rd.scre["active_screen_dict_dict"] = {}
        rd.scre["active_screen_dict_dict_jsonobj"].reset_status()
    elif rd.scre["active_screen_dict_dict_jsonobj"].get_status() != hdef.OKAY:
        return (hdef.NOT_OKAY,
                rd.tab["active_screen_dict_dict_jsonobj"].get_errtext(),
                None)
    # end if
    return (hdef.OKAY,"",rd.scre["active_screen_dict_dict"])
# end def
def save_active_scre_dict(rd,
                             active_scre_dict ):
    """
    :param wb_obj:
    :param active_katalog_dict:
    :return: (status, errtext) = save_active_scre_dict(wb_obj, active_scre_dict )
    """

    file_name = os.path.join(rd.ini["store_path"],rd.ini["active_screen_dict_filename"]+ ".json")

    rd.scre["active_screen_dict_dict_jsonobj"] = hio.DataJson(file_name)

    rd.scre["active_screen_dict_dict_jsonobj"].save(active_scre_dict)
    return (hdef.OKAY,"")
# end def
def get_w_isin_scr(rd,
                   isin_name,
                   scre_name):
    """
    :param wb_obj:
    :param isin:
    :param scre:
    :return: (status, errtext,active_depot) = get_w_isin_scr(wb_obj, isin,scre)
    """

    active_depot = ""
    (status, errtext, active_scre_dict) = get_active_scre_dict(rd)
    if status != hdef.OKAY:
        return (status, errtext,active_depot)

    if scre_name in active_scre_dict.keys():
        for isin in active_scre_dict[scre_name].keys():

            if isin == isin_name:
                active_depot =  active_scre_dict[scre_name][isin]
            # end if
        # end for
    # end for
    return (status, errtext, active_depot)
# end if
