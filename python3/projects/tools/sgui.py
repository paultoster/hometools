#
# ------------------------------------------------------------------------------------------------------
# index = sgui.abfrage_liste_index(liste)
# index = sgui.abfrage_liste_index(liste,"Title")
#
# listeAnzeige = ["Materialname","Materialmesseinheit","Materialabrechnungseinheit"]
# index = sgui.abfrage_liste_index(listeAnzeige)
#
#  index = -1       Cancel
#  index = 0 ... 2  Index der Liste
#
# ------------------------------------------------------------------------------------------------------
# indexListe = sgui.abfrage_liste_indexListe(liste)
# indexListe = sgui.abfrage_liste_indexListe(liste,"Title")
#
# listeAnzeige = ["Materialname","Materialmesseinheit","Materialabrechnungseinheit"]
# indexListe = sgui.abfrage_liste_indexListe(listeAnzeige)
#
#  indexListe = []            Cancel
#  indexListe = [0, ..., 2]  Index Liste
#
# ------------------------------------------------------------------------------------------------------
# (index,indexAbfrage) = sgui.abfrage_liste_index_abfrage_index(liste,listeAbfrage):
# (indexListe,indexAbfrage) = sgui.abfrage_liste_indexListe_abfrage_index(liste,listeAbfrage):
#
# z.B. liste = ["alpha","beta","gamma"] , listeAbfrage = ["Ok","Cancel","Aendern"]
#
# index       = -1
# indexListe = [-1]  keinen Wert
#
#
# ------------------------------------------------------------------------------------------------------
# ddict_out = sgui.abfrage_tabelle(ddict_inp):  default   listeAbfrage = ["okay"]
#
# gibt den geänderten data_set zurück
# Input:
#
# must be set
# ddict_inp["ttable"] = ttable
# or
# ddict_inp["header_liste"] = header_liste
# ddict_inp["data_set_lliste"] = data_set = [a0,a1,a2,..., an],[b0,b1,b2,...,bn], ...  [z0,z1,z2,...,zn]]
#
# optional
# ddict_inp["title"] = 'Tabelle'
# ddict_inp["row_color_dliste"] = ['','black','','red',...]
# ddict_inp["abfrage_liste"] = ["okay","cancel","end","edit",...]
# ddict_inp["auswahl_filter_col_liste"] = ["headername1","headername3"] oder [0,2]
# ddict_inp["GUI_GEOMETRY_WIDTH"] = 1000
# ddict_inp["GUI_GEOMETRY_HEIGHT"] = 600
# ddict_inp["GUI_ICON_FILE"] = file.icon
# ddict_inp["GUI_TITLE"] = text
#
# Ouput:
#
# return ddict_out
# mit
# ddict_out["data_set"]                     return modified data set
# dindex of ddict_inp["abfrage_liste"] if clicked otherwise -1
# ddict_out["irow_select"]                  selcted row if click otherwise -1
# ddict_out["status"]                       status
# ddict_out["errtext"]                      errtext
# ddict_out["data_change_irow_icol_liste"]  list of (irow,icol) from data whih were changed
# ddict_out["data_change_flag"]             are dates changed
#
# ------------------------------------------------------------------------------------------------------
#
# ddict_out = sgui.abfrage_sheet(ddict_inp):  default   listeAbfrage = ["okay"]
#
# gibt den geänderten data_set zurück
# Input:
#
# must be set
# ddict_inp["ttable"] = ttable
# or
# ddict_inp["header_liste"] = header_liste
# ddict_inp["data_set_lliste"] = data_set = [a0,a1,a2,..., an],[b0,b1,b2,...,bn], ...  [z0,z1,z2,...,zn]]
#
# optional
# ddict_inp["title"] = 'Tabelle'
# ddict_inp["row_color_dliste"] = ['','black','','red',...]
#
# oder optional
# ddict_inp["row_col_color_cell_dict_liste"] = [{'row':i,'col':j,'fg':'black','bg':'red'},{'row':i,'col':j,'fg':'','bg':'red'},...]
# fg default is 'black' und bg default is 'white'
#
# ddict_inp["abfrage_liste"] = ["okay","cancel","end","edit",...]
# ddict_inp["auswahl_filter_col_liste"] = ["headername1","headername3"] oder [0,2]
# ddict_inp["GUI_GEOMETRY_WIDTH"] = 1000
# ddict_inp["GUI_GEOMETRY_HEIGHT"] = 600
# ddict_inp["GUI_ICON_FILE"] = file.icon
# ddict_inp["GUI_TITLE"] = text
#
# Ouput:
#
# return ddict_out
# mit
# ddict_out["data_set"]                     return modified data set
# dindex of ddict_inp["abfrage_liste"] if clicked otherwise -1
# ddict_out["irow_select"]                  selcted row if click otherwise -1
# ddict_out["status"]                       status
# ddict_out["errtext"]                      errtext
# ddict_out["data_change_irow_icol_liste"]  list of (irow,icol) from data whih were changed
# ddict_out["data_change_flag"]             are dates changed
#
#
#
# ------------------------------------------------------------------------------------------------------
#
# (ddict,changed_key_liste) = sgui.abfrage_dict(ddict,title=None)
#  Ein dictionary ändern
#
# ------------------------------------------------------------------------------------------------------
#   liste =  abfrage_n_eingabezeilen(liste,vorgabe_liste=None,title=None)
#
#   Gui Abfrage verschiedener Eingaben vorgabe_liste als default-Wert
#   z.B.
#   listeAnzeige = ["Materialname","Materialmesseinheit","Materialabrechnungseinheit"]
#   listeErgebnis = sgui.abfrage_n_eingabezeilen(listeAnzeige)
#
#   oder mit Vorgabewert
#
#   listeAnzeige = ["Materialname","Materialmesseinheit","Materialabrechnungseinheit"]
#   listeWerte   = ["Kaffee","kg","Tassen"]
#   title        = "MAterialauswahl"
#   listeErgebnis = sgui.abfrage_n_eingabezeilen(liste=listeAnzeige, vorgabe_liste=listeWerte,title=title)
#
#   oder mit einzelnen Comboboxen
#
#   listeAnzeige = [["Materialname", ["Kaffee", "Tee", "Eis"]], "Materialmesseinheit", "Materialabrechnungseinheit"]
#   listeDefault = ["Tee", "kg", "Tassen"]
#   listeErgebnis = sgui.abfrage_n_eingabezeilen(liste=listeAnzeige, vorgabe_liste=listeDefault, title="Materialbestimmung")
#
#   bei cancel Rückgabe leer Liste listeErgebnis
#
#   listeErgebnis =  abfrage_n_eingabezeilen_dict(ddict)
#
#   ddict = {}
#   ddict["liste_abfrage"] = listeAnzeige
#   optional
#   ddict["liste_vorgabe"] = listeDefault
#   ddict["title"] = "Materialbestimmung"
#   ddict["liste_immutable"] = [0, 0, 1]   Wenn eins dann wird die Vorgabe gezeigt aber nicht änderbar
#
#   if listeErgebnis is empty cancel was clicked
#
# ------------------------------------------------------------------------------------------------------
# flag = sgui.abfrage_janein(text="Soll abgebrochen werden")
# flag = sgui.abfrage_janein(text="Soll abgebrochen werden",title="Abbruch j/n")
#
#  flag      True/False
#
# ------------------------------------------------------------------------------------------------------
#  sgui.anzeige_text(texteingabe,title=None,textcolor='black') keine Rückgabe
#  Zeigt Text an mit Okay Button ohne return
#  Farben 'black','red','blue','green'...
#
# ------------------------------------------------------------------------------------------------------
# full_file_name = eingabe_file( file_types="*", comment="Waehle oder benenne neue Datei", start_dir=None)
#
# File auswaehlen
# Um ein neues File zu generieren mit folgenden Parameter
# file_types = "*.c *.h"      Filetypen (auch feste namen möglich "abc.py")
# start_dir  = "d:\\abc"	Anfangspfad
# comment    = "Suche Datei"  Windows Leisten text
#
#
# ------------------------------------------------------------------------------------------------------
# dir = abfrage_dir(comment=None,start_dir=None)
#
#  gui um Pfad auszuwählen
#
#
#
# ------------------------------------------------------------------------------------------------------
# selected_file = eingabe_file(file_types="*",comment="Waehle oder benenne neue Datei",start_dir=None)
#
#     eingabe_file (FileSelectBox) um ein neues File zu generieren
#     mit folgenden Parameter
#     file_types = "*.c *.h"      Filetypen (auch feste namen m�glich "abc.py")
#     start_dir  = "d:\\abc"	Anfangspfad
#     comment    = "Suche Datei"  Windows Leisten text
#     return selected_file or None
#
# ------------------------------------------------------------------------------------------------------
# items = abfrage_listbox(liste,smode):
#     """ Listenabfrage Auswahl eines oder mehrere items aus einer Liste
#         Beispiel:
#         liste       Liste von auszuw�hlend
#         smode       "s" singlemode, nur ein item darf ausgew�hlt werden
#                     "e" extended mehrere items
#         Beispiel
#         liste = ["Dieter","Roland","Dirk"]
#         items = abfrage_listbox(liste,"s")
#         for item in items:
#             print "\nName: %s" % liste[item]
# ------------------------------------------------------------------------------------------------------
# filename = abfrage_file(file_types="*.*",comment=None,start_dir=None):
# ------------------------------------------------------------------------------------------------------
# index = radiobutton_dialog(auswahl_liste,title="Auswahl")
#
# Auswahl is auswahl_liste[index], wenn index != -1 Cancel)
# ------------------------------------------------------------------------------------------------------
# index_liste = checkbutton_dialog(auswahl_liste,title="Auswahl",nrows=10,geometry_list=None)
#
# Auswahl mehrere items auswählemn auswahl_liste[index_liste], wenn index == [] => Cancel)
# ------------------------------------------------------------------------------------------------------

import tkinter as Tk
# import tkinter.filedialog
from tkinter.filedialog import askopenfilename
from tkinter import ttk
import tkinter.messagebox
import customtkinter
import os
import sys
import types
# import tkinter.ttk
import string
import copy
import json

# -------------------------------------------------------------------------------
t_path, _ = os.path.split(__file__)
if (t_path == os.getcwd()):
    
    import sstr
    import hfkt as h
    import hfkt_def as hdef
    import hfkt_str as hstr
    import hfkt_type as htype
    import hfkt_list as hlist
    import hfkt_tvar as htvar
    
    import sgui_class_abfrage_n_eingabezeilen as sclass_ane
    import sgui_abfrage_tabelle_class as stabelle_class
    import sgui_abfrage_sheet_class as ssheet_class
    import sgui_abfrage_janein_class as sjanein_class
    import sgui_abfrage_liste_class as sliste_class
    import sgui_anzeige_text_class as stext_class
    import sgui_anzeige_plot_class as splot_class
    import sgui_matplot_date_data_class as smatplot_class
    import sgui_def as sdef
else:
    p_list = os.path.normpath(t_path).split(os.sep)
    if (len(p_list) > 1): p_list = p_list[: -1]
    t_path = ""
    for i, item in enumerate(p_list): t_path += item + os.sep
    if (os.path.normpath(t_path) not in sys.path): sys.path.append(t_path)
    
    from tools import sstr
    from tools import hfkt as h
    from tools import hfkt_def as hdef
    from tools import hfkt_str as hstr
    from tools import hfkt_type as htype
    from tools import hfkt_list as hlist
    from tools import hfkt_tvar as htvar
    from tools import sgui_class_abfrage_n_eingabezeilen as sclass_ane
    from tools import sgui_abfrage_tabelle_class as stabelle_class
    from tools import sgui_abfrage_sheet_class as ssheet_class
    from tools import sgui_abfrage_janein_class as sjanein_class
    from tools import sgui_abfrage_liste_class as sliste_class
    from tools import sgui_anzeige_text_class as stext_class
    from tools import sgui_anzeige_plot_class as splot_class
    from tools import sgui_matplot_date_data_class as smatplot_class
    from tools import sgui_def as sdef
# endif--------------------------------------------------------------------------

OK = 1
NOT_OK = 0
TCL_ALL_EVENTS = 0

GUI_GEOMETRY_WIDTH_BASE = 800
GUI_GEOMETRY_HEIGHT_BASE = 600
GUI_ICON_FILE_BASE = "SGUI.ico"


ABFRAGE_DICT_INDEX = -1
# ===============================================================================
# ========================== abfrage_liste ======================================
# ===============================================================================
def abfrage_liste_index(liste, title=None,geometry_list=None):
    obj = sliste_class.abfrage_liste_class(liste, title=title,geometry_list=geometry_list)
    obj.run()
    index = obj.index
    
    if isinstance(geometry_list,list):
        geometry_list[0] = obj.GUI_GEOMETRY_WIDTH
        geometry_list[1] = obj.GUI_GEOMETRY_HEIGHT
        geometry_list[2] = obj.GUI_GEOMETRY_POSX
        geometry_list[3] = obj.GUI_GEOMETRY_POSY
    # end if

    del obj

    return index


def abfrage_liste_indexListe(liste, title=None,geometry_list=None):
    
    obj = sliste_class.abfrage_liste_class(liste, title=title,geometry_list=geometry_list)
    obj.run()
    indexListe = copy.copy(obj.indexListe)
    
    if isinstance(geometry_list, list):
        geometry_list[0] = obj.GUI_GEOMETRY_WIDTH
        geometry_list[1] = obj.GUI_GEOMETRY_HEIGHT
        geometry_list[2] = obj.GUI_GEOMETRY_POSX
        geometry_list[3] = obj.GUI_GEOMETRY_POSY
    # end if

    del obj

    return indexListe


def abfrage_liste_index_abfrage_index(liste, listeAbfrage, title=None,geometry_list=None):
    obj = sliste_class.abfrage_liste_class(liste, listeAbfrage, title,geometry_list)
    obj.run()
    index = obj.index
    indexAbfrage = obj.indexAbfrage
    if isinstance(geometry_list, list):
        geometry_list[0] = obj.GUI_GEOMETRY_WIDTH
        geometry_list[1] = obj.GUI_GEOMETRY_HEIGHT
        geometry_list[2] = obj.GUI_GEOMETRY_POSX
        geometry_list[3] = obj.GUI_GEOMETRY_POSY
    # end if
    del obj
    return (index, indexAbfrage)


def abfrage_liste_indexListe_abfrage_index(liste, listeAbfrage, title=None,geometry_list=None):
    obj = sliste_class.abfrage_liste_class(liste, listeAbfrage, title,geometry_list)
    obj.run()
    indexListe = obj.indexListe
    indexAbfrage = obj.indexAbfrage
    
    if isinstance(geometry_list,list):
        geometry_list[0] = obj.GUI_GEOMETRY_WIDTH
        geometry_list[1] = obj.GUI_GEOMETRY_HEIGHT
        geometry_list[2] = obj.GUI_GEOMETRY_POSX
        geometry_list[3] = obj.GUI_GEOMETRY_POSY
    # end if
    
    del obj
    return (indexListe, indexAbfrage)

# ===============================================================================
# ========================== abfrage_tabelle =====================================
#


def abfrage_tabelle(ddict_inp):
    '''
    # gibt den geänderten data_set zurück
# Input:
#
# must be set
# ddict_inp["ttable"] = ttable
# or
# ddict_inp["header_liste"] = header_liste
# ddict_inp["data_set_lliste"] = data_set = [a0,a1,a2,..., an],[b0,b1,b2,...,bn], ...  [z0,z1,z2,...,zn]]
#
# optional
# ddict_inp["title"] = 'Tabelle'
# ddict_inp["row_color_dliste"] = ['','black','','red',...]
# ddict_inp["abfrage_liste"] = ["okay","cancel","end","edit",...]
# ddict_inp["auswahl_filter_col_liste"] = ["headername1","headername3"] oder [0,2]
# ddict_inp["GUI_GEOMETRY_WIDTH"] = 1000
# ddict_inp["GUI_GEOMETRY_HEIGHT"] = 600
# ddict_inp["GUI_GEOMETRY_POSX"] = 100
# ddict_inp["GUI_GEOMETRY_POSY"] = 100
# ddict_inp["GUI_ICON_FILE"] = file.icon
# ddict_inp["GUI_TITLE"] = text
#
# Ouput:
#
# return ddict_out
# mit
# ddict_out["data_set"]                     return modified data set
# dindex of ddict_inp["abfrage_liste"] if clicked otherwise -1
# ddict_out["irow_select"]                  selcted row if click otherwise -1
# ddict_out["status"]                       status
# ddict_out["errtext"]                      errtext
# ddict_out["data_change_irow_icol_liste"]  list of (irow,icol) from data whih were changed
# ddict_out["data_change_flag"]             are dates changed
# ddict_out["GUI_GEOMETRY_WIDTH"]
# ddict_out["GUI_GEOMETRY_HEIGHT"]
# ddict_out["GUI_GEOMETRY_POSX"]
# ddict_out["GUI_GEOMETRY_POSY"]

    :param ddict_inp:
    :return:
    '''
    
    obj = stabelle_class.abfrage_tabelle_class(ddict_inp)

    ddict_out = {}
    ddict_out["status"] = obj.status
    ddict_out["errtext"] = obj.errtext
    
    if obj.status == hdef.OKAY:

        if obj.use_ttable:
            ddict_out["ttable"] = htvar.build_table(obj.header_liste,obj.data_set,obj.ttable_type_liste)
        else:
            ddict_out["data_set"] = obj.data_set
        # end if
        ddict_out["index_abfrage"] = obj.index_abfrage
        ddict_out["irow_select"] = obj.current_row
        ddict_out["data_change_irow_icol_liste"] = obj.data_change_irow_icol_liste
        ddict_out["data_change_flag"] = obj.data_change_flag
        
        ddict_out["GUI_GEOMETRY_WIDTH"] = obj.GUI_GEOMETRY_WIDTH
        ddict_out["GUI_GEOMETRY_HEIGHT"] = obj.GUI_GEOMETRY_HEIGHT
        ddict_out["GUI_GEOMETRY_POSX"] = obj.GUI_GEOMETRY_POSX
        ddict_out["GUI_GEOMETRY_POSY"] = obj.GUI_GEOMETRY_POSY
    # end if
    del obj
    return ddict_out
# end def
# ========================== abfrage_tabelle ======================================
# ===============================================================================
# ========================== abfrage_sheet =====================================
#


def abfrage_sheet(ddict_inp):
    '''
    # gibt den geänderten data_set zurück
# Input:
#
# must be set
# ddict_inp["ttable"] = ttable
# or
# ddict_inp["header_liste"] = header_liste
# ddict_inp["data_set_lliste"] = data_set = [a0,a1,a2,..., an],[b0,b1,b2,...,bn], ...  [z0,z1,z2,...,zn]]
#
# optional
# ddict_inp["title"] = 'Tabelle'
# ddict_inp["row_color_dliste"] = ['','black','','red',...]
#
# oder optional
# ddict_inp["row_col_color_cell_dict_liste"] = [{'row':i,'col':j,'fg':'black','bg':'red'},{'row':i,'col':j,'fg':'','bg':'red'},...]
# fg default is 'black' und bg default is 'white'
#

# ddict_inp["abfrage_liste"] = ["okay","cancel","end","edit",...]
# ddict_inp["auswahl_filter_col_liste"] = ["headername1","headername3"] oder [0,2]
# ddict_inp["GUI_GEOMETRY_WIDTH"] = 1000
# ddict_inp["GUI_GEOMETRY_HEIGHT"] = 600
# ddict_inp["GUI_GEOMETRY_POSX"] = 100
# ddict_inp["GUI_GEOMETRY_POSY"] = 100
# ddict_inp["GUI_ICON_FILE"] = file.icon
# ddict_inp["GUI_TITLE"] = text
#
# Ouput:
#
# return ddict_out
# mit
# ddict_out["data_set"]                     return modified data set
# ddict_out["index_abfrage"] dindex of ddict_inp["abfrage_liste"] if clicked otherwise -1
# ddict_out["irow_select"]                  selcted row if click otherwise -1
# ddict_out["selected_cells"]                   boxed rows. d.h. was wurde geschwärzt
# ddict_out["status"]                       status
# ddict_out["errtext"]                      errtext
# ddict_out["data_change_irow_icol_liste"]  list of (irow,icol) from data whih were changed
# ddict_out["data_change_flag"]             are dates changed
# ddict_out["GUI_GEOMETRY_WIDTH"]
# ddict_out["GUI_GEOMETRY_HEIGHT"]
# ddict_out["GUI_GEOMETRY_POSX"]
# ddict_out["GUI_GEOMETRY_POSY"]

    :param ddict_inp:
    :return:
    '''

    obj = ssheet_class.abfrage_sheet_class(ddict_inp)

    ddict_out = {}
    ddict_out["status"] = obj.status
    ddict_out["errtext"] = obj.errtext

    if obj.status == hdef.OKAY:

        if obj.use_ttable:
            ddict_out["ttable"] = htvar.build_table(obj.header_liste, obj.data_set, obj.ttable_type_liste)
        else:
            ddict_out["data_set"] = obj.data_set
        # end if
        ddict_out["index_abfrage"] = obj.index_abfrage
        ddict_out["irow_select"] = obj.current_row
        ddict_out["selected_cells"] = obj.selected_cells
        ddict_out["data_change_irow_icol_liste"] = obj.data_change_irow_icol_liste
        ddict_out["row_col_color_cell_dict_liste"] = obj.row_col_color_cell_dict_liste
        ddict_out["data_change_flag"] = obj.data_change_flag

        ddict_out["GUI_GEOMETRY_WIDTH"] = obj.GUI_GEOMETRY_WIDTH
        ddict_out["GUI_GEOMETRY_HEIGHT"] = obj.GUI_GEOMETRY_HEIGHT
        ddict_out["GUI_GEOMETRY_POSX"] = obj.GUI_GEOMETRY_POSX
        ddict_out["GUI_GEOMETRY_POSY"] = obj.GUI_GEOMETRY_POSY
    # end if
    del obj
    return ddict_out


# end def
# ========================== abfrage_sheet ======================================
# ===============================================================================
# ========================== abfrage_dict =======================================
def abfrage_dict2(ddict,title=None,geometry_list=None,abfrage_liste = None):
    (ddict, changed_key_liste) = abfrage_dict(ddict,title=title,geometry_list=geometry_list,abfrage_liste = abfrage_liste)
    global ABFRAGE_DICT_INDEX
    return (ddict,changed_key_liste,ABFRAGE_DICT_INDEX)
# end def
def abfrage_dict(ddict,title=None,geometry_list=None,abfrage_liste = None):
    DATA_FLOAT = 0
    DATA_INTEGER = 1
    DATA_STRING = 2

    liste = []
    vorgabe_liste = []
    type_liste = []
    index_liste = []
    key_liste = []
    changed_key_liste = []
    for key in ddict.keys():
        if isinstance(ddict[key],str):
            liste.append(f"{key}")
            vorgabe_liste.append(ddict[key])
            type_liste.append(DATA_STRING)
            index_liste.append(-1)
            key_liste.append(key)
        elif isinstance(ddict[key],int):
            liste.append(f"{key}")
            vorgabe_liste.append(str(ddict[key]))
            type_liste.append(DATA_INTEGER)
            index_liste.append(-1)
            key_liste.append(key)
        elif isinstance(ddict[key],float):
            liste.append(f"{key}")
            vorgabe_liste.append(str(ddict[key]))
            type_liste.append(DATA_FLOAT)
            index_liste.append(-1)
            key_liste.append(key)
        elif isinstance(ddict[key],list):
            flag = True
            sub_liste = []
            sub_vorgabe_liste = []
            sub_type_liste = []
            sub_index_liste = []
            sub_key_liste = []
            for i,item in enumerate(ddict[key]):
                if isinstance(item,list):
                    flag = False
                    break
                elif isinstance(item, str):
                    sub_liste.append(f"{key}_{i}")
                    sub_vorgabe_liste.append(item)
                    sub_type_liste.append(DATA_STRING)
                    sub_index_liste.append(i)
                    sub_key_liste.append(key)
                elif isinstance(item, int):
                    sub_liste.append(f"{key}_{i}")
                    sub_vorgabe_liste.append(str(item))
                    sub_type_liste.append(DATA_INTEGER)
                    sub_index_liste.append(i)
                    sub_key_liste.append(key)
                elif isinstance(item, float):
                    sub_liste.append(f"{key}_{i}")
                    sub_vorgabe_liste.append(str(item))
                    sub_type_liste.append(DATA_FLOAT)
                    sub_index_liste.append(i)
                    sub_key_liste.append(key)
                # end
            # end ofr
            if flag:
                liste += sub_liste
                vorgabe_liste += sub_vorgabe_liste
                type_liste += sub_type_liste
                index_liste += sub_index_liste
                key_liste += sub_key_liste
            # end if
        # end if
    # end for
    if len(liste) > 0:
        obj = sclass_ane.abfrage_n_eingabezeilen_class(liste=liste, vorgabe_liste=vorgabe_liste, title=title,geometry_list=geometry_list,abfrage_liste = abfrage_liste)
        liste_ausgabe = obj.eingabeListe
        global ABFRAGE_DICT_INDEX
        ABFRAGE_DICT_INDEX = obj.index_abfrage
        del obj

        if len(liste_ausgabe) == len(liste):

            for i,value in enumerate(liste_ausgabe):
                key = key_liste[i]
                if index_liste[i] < 0:
                    if type_liste[i] == DATA_STRING:
                        if ddict[key] != value:
                            ddict[key] = value
                            changed_key_liste.append(key)
                        # end if
                    elif type_liste[i] == DATA_FLOAT:
                        try:
                            val = float(value)
                            if ddict[key] != val:
                                ddict[key] = val
                                changed_key_liste.append(key)
                            # end if
                        except:
                            print(f"ddict[ {key} = {value} could not be transfered into float")
                        # end try
                    elif type_liste[i] == DATA_INTEGER:
                        try:
                            val = int(value)
                            if ddict[key] != val:
                                ddict[key] = val
                                changed_key_liste.append(key)
                            # end if
                        except:
                            print(f"ddict[ {key} = {value} could not be transfered into int")
                        # end try
                else:
                    index = index_liste[i]
                    if type_liste[i] == DATA_STRING:
                        
                        if ddict[key][index] != value:
                            ddict[key][index] = value
                            if key not in changed_key_liste.keys():
                                changed_key_liste.append(key)
                        # end if
                    elif type_liste[i] == DATA_FLOAT:
                        try:
                            val = float(value)
                            if ddict[key][index] != val:
                                ddict[key][index] = val
                                if key not in changed_key_liste.keys():
                                    changed_key_liste.append(key)
                            # end if
                        except:
                            print(f"ddict[ {key} = {value} could not be transfered into float")
                        # end try
                    elif type_liste[i] == DATA_INTEGER:
                        try:
                            val = int(value)
                            if ddict[key][index] != val:
                                ddict[key][index] = val
                                if key not in changed_key_liste.keys():
                                    changed_key_liste.append(key)
                            # end if
                        except:
                            print(f"ddict[ {key} = {value} could not be transfered into int")
                        # end try
                    # end if
                # end if
            # end for
        # end if
    # end if
    return (ddict,changed_key_liste)
# end def
# ========================== abfrage_dict =======================================
# ===============================================================================


# ===============================================================================
# ========================== abfrage_n_eingabezeilen ============================
def abfrage_n_eingabezeilen(liste, vorgabe_liste=None, title=None):
    """
      Gui Abfrage verschiedener Eingaben
      z.B.
      listeAnzeige = ["Materialname","Materialmesseinheit","Materialabrechnungseinheit"]
      listeErgebnis = sgui.abfrage_n_eingabezeilen(listeAnzeige)
      oder mit Vorgabe
      listeAnzeige = ["Materialname","Materialmesseinheit","Materialabrechnungseinheit"]
      listeDefault = ["Kaffee","kg","Tassen"]
      listeErgebnis = sgui.abfrage_n_eingabezeilen(liste=listeAnzeige,vorgabe_liste=listeDefault,title="Materialbestimmung")
      oder mit eintelnen Comboboxen
      listeAnzeige = [["Materialname",["Kaffee","Tee","Eis"]],"Materialmesseinheit","Materialabrechnungseinheit"]
      listeDefault = ["Tee","kg","Tassen"]
      listeErgebnis = sgui.abfrage_n_eingabezeilen(liste=listeAnzeige,vorgabe_liste=listeDefault,title="Materialbestimmung")
      
      if listeErgebnis is empty cancel was clicked
      
    """
    obj = sclass_ane.abfrage_n_eingabezeilen_class(liste=liste, vorgabe_liste=vorgabe_liste, title=title)
    liste = obj.eingabeListe
    del obj
    return liste
# end def

def abfrage_n_eingabezeilen_dict(ddict):
    """
      Gui Abfrage verschiedener Eingaben
      z.B.
      
      listeAnzeige = ["Materialname","Materialmesseinheit","Materialabrechnungseinheit"]
      
      oder mit eintelnen Comboboxen
      
      listeAnzeige = [["Materialname",["Kaffee","Tee","Eis"]],"Materialmesseinheit","Materialabrechnungseinheit"]
      listeErgebnis = sgui.abfrage_n_eingabezeilen(listeAnzeige)
      
      oder mit Vorgabe
      
      listeAnzeige = ["Materialname","Materialmesseinheit","Materialabrechnungseinheit"]
      listeDefault = ["Kaffee","kg","Tassen"]
      
      ddict = {}
      ddict["liste_abfrage"] = listeAnzeige
      optional
      ddict["liste_vorgabe"] = listeDefault
      ddict["title"] = "Materialbestimmung"
      ddict["liste_immutable"] = [0,0,1]              Wenn eins dann wird die Vorgabe gezeigt aber nicht änderbar
      
      if listeErgebnis is empty cancel was clicked

    """
    
    if "liste_abfrage" not in ddict.keys():
        raise Exception(f"dictionary ddict hat keine key: \"liste_abfrage\" ")
    # end if
    
    if"liste_vorgabe" in ddict.keys():
        vorgabe_liste = ddict["liste_vorgabe"]
    else:
        vorgabe_liste = None
    # end if

    if"title" in ddict.keys():
        title = ddict["title"]
    else:
        title = None
    # end if

    if"liste_immutable" in ddict.keys():
        liste_immutable = ddict["liste_immutable"]
    else:
        liste_immutable = None
    # end if
    geometry_list = []
    keys = ["GUI_GEOMETRY_WIDTH","GUI_GEOMETRY_HEIGHT","GUI_GEOMETRY_POSX","GUI_GEOMETRY_POSY"]
    for key in keys:
        if key in ddict.keys():
            geometry_list.append(ddict[key])
        # end if
    # end ofr
    if len(geometry_list) < 4:
        geometry_list = None
    # end if
    
    obj = sclass_ane.abfrage_n_eingabezeilen_class(liste=ddict["liste_abfrage"], vorgabe_liste=vorgabe_liste, title=title, liste_immutable=liste_immutable,geometry_list=geometry_list)
    liste = obj.eingabeListe

    for key in keys:
        wert = getattr(obj,key)
        ddict[key] = wert
    # end ofr

    del obj
    return liste


# end def
def abfrage_eingabezeile(anzeigename, vorgabe=None, title=None):
    '''

    :param anzeigename:
    :param vorgabe:
    :param title:
    :return:
    '''

    ddict = {}
    ddict["liste_abfrage"] = [anzeigename]
    if vorgabe:
        ddict["liste_vorgabe"] = [vorgabe]
    ddict["title"] = title

    listeErgebnis = abfrage_n_eingabezeilen_dict(ddict)

    if len(listeErgebnis)==0:
        return ""

    return listeErgebnis[0]
# end def
# ========================== abfrage_n_eingabezeilen ============================
# ===============================================================================

# ===============================================================================
# ========================== modify_variable ============================
def modify_variable(var,title="Editiere in der Syntax variable",geometry_list=None,comment_dict=None):
    '''

    Hiermit kann eine Variable dict oder liste und auch nested im text modifiziert werden


    :param ddict:
    :param key:
    :return:
    '''
    
    
    
    try:
        json_obj = json.dumps(var, indent=2)

    except Exception as e:
        raise Exception(f"An error occurred while reading the data {var}")

    if comment_dict != None:
        for key,value in comment_dict.items():
            json_obj = hstr.search_var_insert_py_comment_at_start_of_line(json_obj,key,value)
        # end for
    # end if

    runflag = True
    while( runflag):
    
        json_dump = abfrage_text(json_obj, title=title, textcolor='blue',build_string=True,geometry_list=geometry_list)

        json_dump = hstr.elim_py_comment(json_dump)
    
        if len(json_dump) == 0:
            runflag = False
        else:
            try:
                var = json.loads(json_dump)
                runflag = False
            except Exception as e:
                texteingabe = f"An error occurred while reading the text \n\n\"{json_dump}\" \n message with {e}"
                anzeige_text(texteingabe, title="Fehler Syntax in Eingabe", textcolor='red')
                json_obj = json_dump
            # end try
        # end if
    # end while
    
    return var
# ========================== modify_variable ============================
# ===============================================================================


# ===============================================================================
# ========================== abfrage_janein ============================
def abfrage_janein(text=None, title=None):
    """
      Gui Abfrage Ja-Nein
      return True  (Ja)
             False (Nein)
    """
    obj = sjanein_class.abfrage_janein_class(text=text, title=title)
    flagJa = obj.flagJa
    del obj
    
    if (flagJa):
        return True
    else:
        return False



# ========================== anzeige_text ========================================
# ===============================================================================
def anzeige_text(texteingabe, title=None, textcolor='black',geometry_list=None,font="Verdana"):
    text_liste = []
    
    if (isinstance(texteingabe, str)):
        text_liste = texteingabe.split('\n')
    elif (isinstance(texteingabe, list)):
        text_liste = texteingabe
    
    obj = stext_class.anzeige_text_class(text_liste, title, textcolor,geometry_list=geometry_list,font=font)
    
    del obj


def abfrage_text(textvorgabe, title=None, textcolor='black',build_string= False,geometry_list=None):
    '''
    
    :param textvorgabe:
    :param title:
    :param textcolor:
    :return: textrueckgabe =  abfrage_text(textvorgabe, title=None, textcolor='black')
    '''
    text_liste = []
    
    if (isinstance(textvorgabe, str)):
        text_liste = textvorgabe.split('\n')
    elif (isinstance(textvorgabe, list)):
        text_liste = textvorgabe
    
    obj = stext_class.anzeige_text_class(text_liste, title, textcolor,True,geometry_list=geometry_list)
    
    if build_string:
        textrueckgabe = ""
        for i, t in enumerate(obj.str_liste_out):
            if i > 0:
                textrueckgabe += "\n" + t
            else:
                textrueckgabe += t
            # end if
        # end for
    else:
        textrueckgabe = obj.str_liste_out
    # end if
    
    del obj
    
    return textrueckgabe

# ========================== abfrage_dir ========================================
# ===============================================================================
def abfrage_dir(comment=None, start_dir=None):
    """ gui f�r Pfad auszuw�hlen """
    import traceback
    
    global dirlist
    
    try:
        root = tkinter.ttk.Tk()
        dirlist = DirList(root, start_dir, comment)
        dirlist.mainloop()
        if (dirlist.dlist_dir == ""):
            dirname = None
        else:
            dirname = dirlist.dlist_dir + "\\"
        dirlist.destroy()
        
        if (not os.path.exists(dirname) and dirname):
            
            comment = "Soll das Verzeichnis <%s> angelegt werden??" % dirname
            if (abfrage_ok_box(comment)):
                os.makedirs(dirname)
            else:
                dirname = None
    
    
    except:
        t, v, tb = sys.exc_info()
        dirname = None
        text = "Error running the demo script:\n"
        for line in traceback.format_exception(t, v, tb):
            text = text + line + '\n'
            d = tkinter.messagebox.showerror('tkinter.ttk Demo Error', text)
    return dirname


# ========================== eingabe_file ========================================
# ===============================================================================
def eingabe_file(file_types="*.*", comment="Waehle oder benenne neue Datei", start_dir=None):
    """
    eingabe_file (FileSelectBox) um ein neues File zu generieren
                                mit folgenden Parameter
    file_types = "*.c *.h"      Filetypen (auch feste namen m�glich "abc.py")
    start_dir  = "d:\\abc"	Anfangspfad
    comment    = "Suche Datei"  Windows Leisten text
    return selected_file or None
    """
    selected_file = None
    count = 0
    while (count < 10):
        count = count + 1
        root = tkinter.Tk()
        root.title('Tkinter Open File Dialog')
        root.resizable(False, False)
        root.geometry('300x150')

        selected_file = askopenfilename(filetypes=file_types,title=comment,initialdir=start_dir)

        root.mainloop()

        if (os.path.exists(selected_file)):
            
            if (abfrage_ok_box(text="Die Datei <%s> existiert bereits" % selected_file) == OK):
                return selected_file
        else:
            return selected_file


class SFileSelectBox:
    TCL_ALL_EVENTS = 0
    SELECTED_FILE = ""
    
    def __init__(self, w, file_types=None, text=None, start_dir=None):
        
        self.root = w
        self.exit_flag = False
        
        z = w.winfo_toplevel()
        
        # Extension
        if (not file_types or not isinstance(file_types, str)):
            file_types = "*.*"
        
        # Comment
        if (text and isinstance(text, str)):
            z.wm_title(text)
        else:
            z.wm_title("Waehle eine Datei aus")
        
        # Start Directory
        if (not start_dir or not isinstance(start_dir, str)):
            start_dir = os.getcwd()

        # bd = 20

        top = Tk.Frame(w,relief=Tk.FLAT)

        top.fselect = Tk.FileSelectBox(top \
                                                , dir=start_dir \
                                                , pattern=file_types \
                                                )
        
        top.okbtn = tkinter.ttk.Button(top \
                                       , text='Ok' \
                                       , width=10 \
                                       , command=lambda x=top: self.okcmd(x) \
                                       )
        
        top.quitbtn = tkinter.ttk.Button(top \
                                         , text='Quit' \
                                         , width=10 \
                                         , command=lambda x=top: self.quitcmd(x) \
                                         )
        
        top.pack(expand='yes' \
                 , fill='both' \
                 , side=tkinter.ttk.TOP \
                 )
        
        top.fselect.pack(expand=1 \
                         , fill=tkinter.ttk.BOTH \
                         , padx=4 \
                         , pady=4 \
                         , side=tkinter.ttk.LEFT \
                         )
        
        top.okbtn.pack(side=tkinter.ttk.BOTTOM)
        
        top.quitbtn.pack(side=tkinter.ttk.BOTTOM)
        
        z.wm_protocol("WM_DELETE_WINDOW" \
                      , lambda x=top: self.quitcmd(x) \
                      )
    
    def okcmd(self, top):
        self.SELECTED_FILE = top.fselect.cget('value')
        self.exit_flag = True
    
    def quitcmd(self, top):
        self.SELECTED_FILE = ""
        self.exit_flag = True
    
    def mainloop(self):
        while not self.exit_flag:
            self.root.tk.dooneevent(TCL_ALL_EVENTS)
    
    def destroy(self):
        self.root.destroy()


# ========================== abfrage_listbox ========================================
# ===============================================================================
def abfrage_listbox(liste, smode):
    """ Listenabfrage Auswahl eines oder mehrere items aus einer Liste
        Beispiel:
        liste       Liste von auszuw�hlend
        smode       "S" singlemode, nur ein item darf ausgew�hlt werden
                    "E" extended mehrere items
        Beispiel
        liste = ["Dieter","Roland","Dirk"]
        items = abfrage_listbox(liste,"s")
        for item in items:
            print "\nName: %s" % liste[item]
    """
    
    t = slistbox(liste=liste, smode=smode)
    t.tk.mainloop()
    
    items = t.items
    # t.tk.destroy()
    
    return items


class slistbox:
    def __init__(self, liste, smode="E"):
        self.tk = Tk.Tk()
        self.name = "Listbox"
        self.items = []
        
        # liste auf H�he und Breite auswerten
        lh = len(liste)
        lw = 0
        for item in liste:
            lw = max(lw, len(item))
        if lh > 30:
            lh1 = 30
            hscroll = 1
        else:
            lh1 = lh
            hscroll = 0
        
        if (smode == "S" or smode == "s"):
            selectm = Tk.SINGLE
        else:
            selectm = Tk.EXTENDED
        
        # Listbox erstellen
        if hscroll > 0:  # mit vertikal Scrollbar
            
            hscrollbar = Tk.Scrollbar(self.tk)
            hscrollbar.pack(side=Tk.RIGHT, fill=Tk.Y)
            self.listbox = Tk.Listbox(self.tk, height=lh1, width=30
                                      , selectmode=selectm
                                      , yscrollcommand=hscrollbar.set)
            self.listbox.pack(side=Tk.LEFT, fill=Tk.Y)
            hscrollbar.config(command=self.listbox.yview)
        
        else:  # ohne Scrollbar
            self.listbox = Tk.Listbox(self.tk, height=lh1, width=30
                                      , selectmode=selectm)
            self.listbox.pack()
        
        # Bindung zum Beenden
        self.listbox.bind_all('<Return>', self.get_items_and_close)
        
        # Listbox f�llen
        for item in liste:
            self.listbox.insert('end', item)
    
    def get_items_and_close(self, event):
        
        # items abfragen
        items = self.listbox.curselection()
        
        # wegen alter Version transformieren
        try:
            items = map(string.atoi, items)
        except ValueError:
            pass
        
        # items an struktur �bergeben
        for i in items:
            self.items.append(int(i))
        
        # widget l�schen
        return


# ========================== abfrage_ok_box ========================================
# ===============================================================================
def abfrage_ok_box(text="Ist das okay"):
    root = Tk.Tk()
    f = SOkCancelBox(root, text)
    f.mainloop()
    f.destroy()
    return f.OK_FLAG


class SOkCancelBox:
    TCL_ALL_EVENTS = 0
    
    def __init__(self, w, comment=None):
        
        self.root = w
        self.exit_flag = False
        self.OK_FLAG = False
        
        z = w.winfo_toplevel()
        
        # Comment
        if (comment and isinstance(comment, str)):
            pass
        else:
            comment = "Ok oder Cancel"
        
        top = tkinter.ttk.Frame(w \
                                , relief=tkinter.ttk.FLAT \
                                , bd=20 \
                                )
        
        ##        top.label = tkinter.ttk.Label(w, padx=20, pady=10, bd=1, relief=tkinter.ttk.RAISED,
        ##		    anchor=tkinter.ttk.CENTER, text=comment)
        top.label = tkinter.ttk.Label(top, bd=1, relief=tkinter.ttk.RAISED,
                                      anchor=tkinter.ttk.CENTER, text=comment)
        
        top.okbtn = tkinter.ttk.Button(top \
                                       , text='Ok' \
                                       , width=10 \
                                       , command=lambda x=top: self.okcmd(x) \
                                       )
        
        top.quitbtn = tkinter.ttk.Button(top \
                                         , text='Cancel' \
                                         , width=10 \
                                         , command=lambda x=top: self.quitcmd(x) \
                                         )
        
        top.pack(expand='yes' \
                 , fill='both' \
                 , side=tkinter.ttk.TOP \
                 )
        
        top.label.pack(side=tkinter.ttk.TOP)
        top.okbtn.pack(side=tkinter.ttk.BOTTOM)
        
        top.quitbtn.pack(side=tkinter.ttk.BOTTOM)
        
        z.wm_protocol("WM_DELETE_WINDOW" \
                      , lambda x=top: self.quitcmd(x) \
                      )
    
    def okcmd(self, top):
        self.OK_FLAG = True
        self.exit_flag = True
    
    def quitcmd(self, top):
        self.OK_FLAG = False
        self.exit_flag = True
    
    def mainloop(self):
        while not self.exit_flag:
            self.root.tk.dooneevent(TCL_ALL_EVENTS)
    
    def destroy(self):
        self.root.destroy()


#
# ========================== abfrage_liste_scroll ========================================
# ===============================================================================

def abfrage_liste_scroll(liste, comment=None, cols=70, rows=20, multi=0):
    """ Listenabfrage Auswahl eines items aus einer Liste
        wobei auf dem Bildschirm gescrollt wird (da lange und gro�)
        Wenn kein Wert zur�ckgegeben, dann okay = 0
        Es werden die Werte in einer Liste zur�ckgegeben, wenn multi=1
        Es k�nnen mehrere Werte getrennt mit Komma eingeben werden.
        Es wird nur ein Wert zur�ckgegeben, wenn multi=0 (default)

        Beispiel:
        liste = (("","Ueberschrift"),
                 ("a","Daten einladen/anlegen"),
                 ("b","Daten speichern"),
                 ("c","Daten speichern"))
        (val,okay) = abfrage_liste(liste,cols=70,rows=20,multi=0)

        EIngabe a   => val = "a", okay = 1

        val = abfrage_liste(liste,cols=70,rows=20,multi=0)
        Eingabe a,c => val = ["a","c"]
        oder Beispiel:
        liste = ("Daten einladen/anlegen",
                 "Daten speichern",
                 "Daten speichern")
        val = abfrage_liste(liste,cols=70,rows=20)

        EIngabe 1   => val = 0, okay = 1

    """
    icount = 0
    if (not h.is_list(liste[0]) \
        and not h.is_tuple(liste[0])):
        
        nliste = []
        ic = 0
        for item in liste:
            ic = ic + 1
            nliste.append(["%i" % ic, item])
        liste = nliste
    ##        print "abfrage_liste.error: liste hat nicht das korrekte Format"
    ##        print liste
    ##        return None
    
    # alles in eine Liste formatieren
    lliste = []
    if (comment):
        t = comment
        while len(t) > 0:
            idum = min(cols, len(t))
            tdum = t[0:idum]
            lliste.append(tdum)
            t = t[idum:len(t)]
    
    auswahl_liste = []
    for i in range(len(liste)):
        
        if (isinstance(liste[i][0], str)):
            tdum = "%3s" % liste[i][0]
        elif (isinstance(liste[i][0], int)):
            tdum = "%3i" % liste[i][0]
        elif (isinstance(liste[i][0], float)):
            tdum = "%3f" % liste[i][0]
        else:
            print("abfrage_liste_scroll.error: liste[i][0] hat nicht das korrekte Format")
            print(liste[i][0])
            return None, 0
        auswahl_liste.append(sstr.elim_ae(tdum, ' '))
        if (len(tdum) > 0):
            tdum = tdum + ":"
        else:
            tdum = tdum + " "
        
        t = liste[i][1]
        
        while len(t) > 0:
            if (len(tdum) >= cols):
                lliste.append(tdum)
                tdum = "    "
            l1 = min(cols - len(tdum), len(t))
            tdum = tdum + t[0:l1]
            t = t[l1:len(t)]
        lliste.append(tdum)
    
    end_sign = "e"
    while (end_sign in auswahl_liste):
        end_sign = end_sign + "e"
    
    iact = 0
    inp = "-"
    l1 = len(lliste)
    while (True):
        
        if (inp == "+"):
            iact = min(iact + rows - 1, max(0, l1 - rows + 1))
        if (inp == "-"):
            iact = max(0, iact - rows + 1)
        
        ic = iact
        ie = max(min(l1, iact + rows - 1), 0)
        while (ic < ie):
            print(lliste[ic])
            ic = ic + 1
        if (l1 > rows - 1):
            if (multi):
                inp = input("<+,-," + end_sign + ",Wert(e)(,)> : ")
            else:
                inp = input("<+,-," + end_sign + ",Wert> : ")
        else:
            if (multi):
                inp = input("<" + end_sign + ",Wert(e)(,)> : ")
            else:
                inp = input("<" + end_sign + ",Wert> : ")
        
        if (inp == end_sign):
            return None, 0
        
        if (not (l1 > rows - 1 and (inp == "+" or inp == "-"))):
            if (multi):
                linp = inp.split(",")
                liste = []
                for inp in linp:
                    if (inp in auswahl_liste and len(inp) > 0):
                        for i in range(len(auswahl_liste)):
                            if (inp == auswahl_liste[i]):
                                liste.append(inp)
                if (len(liste) > 0):
                    return liste, 1
            else:
                if (inp in auswahl_liste and len(inp) > 0):
                    for i in range(len(auswahl_liste)):
                        if (inp == auswahl_liste[i]):
                            return inp, 1


#
# ========================== abfrage_liste_scroll ========================================
# ===============================================================================
def abfrage_liste(liste, comment=None):
    """ Listenabfrage Auswahl eines items aus einer Liste
        Beispiel:
        liste = (("0","Daten einladen/anlegen"),
                 ("1","Daten speichern"),
                 ("","Ist nur Kommenatr"))
        val = abfrage_liste(liste)
    """
    icount = 0
    if (not h.is_list(liste[0]) \
        and not h.is_tuple(liste[0])):
        
        print("abfrage_liste.error: liste hat nicht das korrekte Format")
        print(liste)
        return None
    else:
        print(" ")
        if (comment):
            print(comment)
            print(" ")
        while icount < 10:
            icount = icount + 1
            for i in range(0, len(liste), 1):
                
                if (isinstance(liste[i][0], str)):
                    print("%3s  %s" % (liste[i][0], liste[i][1]))
                elif (isinstance(liste[i][0], int)):
                    print("%3i  %s" % (liste[i][0], liste[i][1]))
                elif (isinstance(liste[i][0], float)):
                    print("%3f  %s" % (liste[i][0], liste[i][1]))
                else:
                    print("abfrage_liste.error: liste[i][0] hat nicht das korrekte Format")
                    print(liste[i][0])
                    return None
            
            x = input("\nAuswahl : ")
            
            if (len(x) > 0):
                
                for i in range(0, len(liste), 1):
                    
                    if (isinstance(liste[i][0], str)):
                        if x == liste[i][0]:
                            return x
                    elif (isinstance(liste[i][0], int)):
                        if int(x) == liste[i][0]:
                            return int(x)
                    elif (isinstance(liste[i][0], float)):
                        if (abs(float(x) - liste[i][0]) < 1.0e-10):
                            return float(x)
            
            print("\nFalsche Eingabe: %s " % x)
        return None
    return None


#
# ========================== eingabe_int ========================================
# ===============================================================================
def eingabe_int(comment):
    """ Eingabe von einem int-Wert mit Kommentar abgefragt """
    ival = int(0)
    io_flag = 0
    c = comment + " : "
    while (io_flag == 0):
        x = raw_input(c)
        if (len(x) == 0):
            ival = int(0)
        else:
            try:
                ival = int(x)
                io_flag = 1
            except ValueError:
                print("\n Falsche Eingabe, nochmal !!!")
    
    return ival


# ========================== eingabe_float ========================================
# ===============================================================================
def eingabe_float(comment):
    """ Eingabe von einem float-Wert mit Kommentar abgefragt """
    fval = float(0)
    io_flag = 0
    c = comment + " : "
    while (io_flag == 0):
        x = raw_input(c)
        if (len(x) == 0):
            fval = float(0)
        else:
            try:
                fval = float(x)
                io_flag = 1
            except ValueError:
                print("\n Falsche Eingabe, nochmal !!!")
    
    return fval


# ========================== eingabe_jn ========================================
# ===============================================================================

def eingabe_jn(comment, default=None):
    """ Eingabe von einem ja oder nein-Wert mit Kommentar abgefragt
        comment: Kommentar
        default: True oder "ja", False oder "nein"
    """
    if (default != None):
        if (isinstance(default, bool)):
            if (default):
                def_sign = 'j'
            else:
                def_sign = 'n'
        elif (isinstance(default, str)):
            if (default[0] == 'j' or default[0] == 'J' or \
                default[0] == 'y' or default[0] == 'Y'):
                def_sign = 'j'
            else:
                def_sign = 'n'
        else:
            def_sign = 'n'
    
    if (default != None):
        frage = "j/n <def:%s> : " % def_sign
    else:
        frage = "j/n : "
    
    io_flag = 0
    while (io_flag == 0):
        print(comment)
        x = raw_input(frage)
        if (len(x) == 0):
            if (default != None):
                x = def_sign
            else:
                x = 'p'
        if (x[0] == 'j' or x[0] == 'J' or \
            x[0] == 'y' or x[0] == 'Y'):
            
            erg = True
            io_flag = 1
        elif (x[0] == 'n' or x[0] == 'N'):
            erg = False
            io_flag = 1
        else:
            print("\n Falsche Eingabe, nochmal !!!")
    
    return erg


def abfrage_ok_box(text="Ist das okay"):
    root = tkinter.ttk.Tk()
    f = SOkCancelBox(root, text)
    f.mainloop()
    f.destroy()
    return f.OK_FLAG


def abfrage_dir(comment=None, start_dir=None):
    """ gui f�r Pfad auszuw�hlen """
    import traceback
    
    global dirlist
    
    try:
        root = tkinter.ttk.Tk()
        dirlist = DirList(root, start_dir, comment)
        dirlist.mainloop()
        if (dirlist.dlist_dir == ""):
            dirname = None
        else:
            dirname = dirlist.dlist_dir + "\\"
        dirlist.destroy()
        
        if (not os.path.exists(dirname) and dirname):
            
            comment = "Soll das Verzeichnis <%s> angelegt werden??" % dirname
            if (abfrage_ok_box(comment)):
                os.makedirs(dirname)
            else:
                dirname = None
    
    
    except:
        t, v, tb = sys.exc_info()
        dirname = None
        text = "Error running the demo script:\n"
        for line in traceback.format_exception(t, v, tb):
            text = text + line + '\n'
            d = tkinter.messagebox.showerror('tkinter.ttk Demo Error', text)
    return dirname


def abfrage_sub_dir(comment=None, start_dir=None):
    """ gui f�r Unterpfad von start_dir auszuw�hlen """
    import traceback
    
    global dirlist
    
    if (not os.path.exists(start_dir)):
        print("Das angegebene Start-Verzeichnis <%s> exsistiert nicht !!!" % start_dir)
        return None
    
    dirname = None
    dir_not_found = True
    while dir_not_found:
        try:
            root = tkinter.ttk.Tk()
            dirlist = DirList(root, start_dir, comment, True)
            dirlist.mainloop()
            
            if (dirlist.quit_flag):
                dirlist.destroy()
                return None
            
            if (dirlist.dlist_dir == ""):
                dirname = None
            else:
                dirname = dirlist.dlist_dir + "\\"
            dirlist.destroy()
        except:
            t, v, tb = sys.exc_info()
            dirname = None
            text = "Error running the demo script:\n"
            for line in traceback.format_exception(t, v, tb):
                text = text + line + '\n'
                d = tkinter.messagebox.showerror('tkinter.ttk Demo Error', text)
        
        dirname1 = sstr.change_max(dirname, "\\", "/")
        start_dir1 = sstr.change_max(start_dir, "\\", "/")
        if ((not os.path.exists(dirname)) or \
            (not dirname) or \
            (sstr.such(sstr.change_max(string.lower(dirname), "\\", "/"), \
                       sstr.change_max(string.lower(start_dir), "\\", "/"), "vs") != 0)):
            
            print("Verzeichnis <%s> liegt nicht in der start_dir <%s>" \
                  % (dirname, start_dir))
        else:
            dir_not_found = False
    
    return dirname


# ========================== abfrage_file ========================================
# ===============================================================================
def abfrage_file(file_types="*.*", comment=None, start_dir=None):
    """
    abfrage_file (FileSelectBox) um ein bestehendes Fiele einzuladen mit folgenden Parameter
    file_types = "*.c *.h"      Filetypen (auch feste namen m�glich "abc.py")
    start_dir  = "d:\\abc"	Anfangspfad
    comment    = "Suche Datei"  Windows Leisten text
    """
    # root = tkinter.ttk.Tk()
    # f = SFileSelectBox(root,file_types,comment,start_dir)
    # f.mainloop()
    # f.destroy()
    # return f.SELECTED_FILE
    
    if (not comment):
        comment = "search a file"
    
    if (not start_dir):
        start_dir = "D:/"
    
    ft = ("", file_types)
    
    root = tkinter.Tk()
    
    name = askopenfilename(parent=root,
                           initialdir=start_dir,
                           filetypes=(ft, ("All Files", "*.*")),
                           title=comment
                           )
    
    root.destroy()
    
    return name


def eingabe_file(file_types="*.*", comment="Waehle oder benenne neue Datei", start_dir=None):
    """
    eingabe_file (FileSelectBox) um ein neues File zu generieren
                                mit folgenden Parameter
    file_types = "*.c *.h"      Filetypen (auch feste namen m�glich "abc.py")
    start_dir  = "d:\\abc"	Anfangspfad
    comment    = "Suche Datei"  Windows Leisten text
    return selected_file or None
    """
    selected_file = None
    count = 0
    while (count < 10):
        count = count + 1
        root = Tk.Tk()
        f = SFileSelectBox(root, file_types, comment, start_dir)
        f.mainloop()
        f.destroy()
        print(f.SELECTED_FILE)
        selected_file = f.SELECTED_FILE
        del f
        
        if (os.path.exists(selected_file)):
            
            if (abfrage_ok_box(text="Die Datei <%s> existiert bereits" % selected_file) == OK):
                return selected_file
        else:
            return selected_file


def eingabe_int(comment):
    """ Eingabe von einem int-Wert mit Kommentar abgefragt """
    ival = int(0)
    io_flag = 0
    c = comment + " : "
    while (io_flag == 0):
        x = raw_input(c)
        if (len(x) == 0):
            ival = int(0)
        else:
            try:
                ival = int(x)
                io_flag = 1
            except ValueError:
                print("\n Falsche Eingabe, nochmal !!!")
    
    return ival


def eingabe_string(comment):
    """ Eingabe von string-Wert mit Kommentar abgefragt """
    strval = ""
    io_flag = 0
    c = comment + " : "
    while (io_flag == 0):
        x = raw_input(c)
        if (len(x) > 0):
            try:
                strval = x
                io_flag = 1
            except ValueError:
                print("\n Falsche Eingabe, nochmal !!!")
    
    return strval


# ========================== eingabe_float ========================================
# ===============================================================================
def eingabe_float(comment):
    """ Eingabe von einem float-Wert mit Kommentar abgefragt """
    fval = float(0)
    io_flag = 0
    c = comment + " : "
    while (io_flag == 0):
        x = raw_input(c)
        if (len(x) == 0):
            fval = float(0)
        else:
            try:
                fval = float(x)
                io_flag = 1
            except ValueError:
                print("\n Falsche Eingabe, nochmal !!!")
    
    return fval


# ========================== eingabe_jn ========================================
# ===============================================================================
def eingabe_jn(comment, default=None):
    """ Eingabe von einem ja oder nein-Wert mit Kommentar abgefragt
        comment: Kommentar
        default: True oder "ja", False oder "nein"
        R�ckgabe True (ja) oder False (nein)
    """
    if (default != None):
        if (isinstance(default, bool)):
            if (default):
                def_sign = 'j'
            else:
                def_sign = 'n'
        elif (isinstance(default, str)):
            if (default[0] == 'j' or default[0] == 'J' or \
                default[0] == 'y' or default[0] == 'Y'):
                def_sign = 'j'
            else:
                def_sign = 'n'
        else:
            def_sign = 'n'
    
    if (default != None):
        frage = "j/n <def:%s> : " % def_sign
    else:
        frage = "j/n : "
    
    io_flag = 0
    while (io_flag == 0):
        print(comment)
        x = input(frage)
        if (len(x) == 0):
            if (default != None):
                x = def_sign
            else:
                x = 'p'
        if (x[0] == 'j' or x[0] == 'J' or \
            x[0] == 'y' or x[0] == 'Y'):
            
            erg = True
            io_flag = 1
        elif (x[0] == 'n' or x[0] == 'N'):
            erg = False
            io_flag = 1
        else:
            print("\n Falsche Eingabe, nochmal !!!")
    
    return erg


# ========================== abfrage_file ========================================
# ===============================================================================
def abfrage_file(file_types="*.*", comment=None, start_dir=None, default_extension=None, file_names=None):
    """
    filename = abfrage_file (FileSelectBox) um ein bestehendes Fiele einzuladen mit folgenden Parameter
    file_types = ["*.c","*.h"]      Filetypen (auch feste namen möglich "abc.py")
    comment    = "Suche Datei"  Windows Leisten text
    start_dir  = "d:\\abc"	Anfangspfad
    default_extension = "txt"
    file_names = ["C-Files","H-Files"]
  
    """
    ##    root = tkinter.ttk.Tk()
    ##    f = SFileSelectBox(root,file_types,comment,start_dir)
    ##    f.mainloop()
    ##    f.destroy()
    ##    return f.SELECTED_FILE
    
    if (default_extension and h.such(default_extension, ".", "vs") != 0):
        default_extension = "." + default_extension
    
    if (isinstance(file_types, str)):
        file_types = [file_types]
    
    format_liste = []
    if (file_names and isinstance(file_names, str)):
        file_names = [file_names]
    for i in range(len(file_types)):
        if (file_names and i < len(file_names)):
            format_liste.append([file_types[i], file_names[i]])
        else:
            format_liste.append((file_types[i], file_types[i]))
    
    root = tkinter.Tk()
    name = tkinter.filedialog.askopenfilename(master=root,
                                              defaultextension=default_extension,
                                              filetypes=format_liste,
                                              initialdir=start_dir,
                                              title=comment)
    root.destroy()
    name = h.change(name, "/", os.sep)
    
    return name


# enddef
def abfrage_files(file_types="*.*", comment=None, start_dir=None, default_extension=None, file_names=None):
    """
    filename = abfrage_file (FileSelectBox) um ein bestehendes Fiele einzuladen mit folgenden Parameter
    file_types = ["*.c","*.h"]      Filetypen (auch feste namen möglich "abc.py")
    comment    = "Suche Datei"  Windows Leisten text
    start_dir  = "d:\\abc"	Anfangspfad
    default_extension = "txt"
    file_names = ["C-Files","H-Files"]

    """
    ##    root = tkinter.ttk.Tk()
    ##    f = SFileSelectBox(root,file_types,comment,start_dir)
    ##    f.mainloop()
    ##    f.destroy()
    ##    return f.SELECTED_FILE

    if (default_extension and h.such(default_extension, ".", "vs") != 0):
        default_extension = "." + default_extension

    if (isinstance(file_types, str)):
        file_types = [file_types]

    format_liste = []
    if (file_names and isinstance(file_names, str)):
        file_names = [file_names]
    for i in range(len(file_types)):
        if (file_names and i < len(file_names)):
            format_liste.append([file_types[i], file_names[i]])
        else:
            format_liste.append((file_types[i], file_types[i]))

    root = tkinter.Tk()
    names = tkinter.filedialog.askopenfilenames(master=root,
                                              defaultextension=default_extension,
                                              filetypes=format_liste,
                                              initialdir=start_dir,
                                              title=comment)
    root.destroy()
    names = [h.change(name, "/", os.sep) for name in names]

    return names


# enddef
def radiobutton_dialog(auswahl_liste,title="Auswahl"):
    """
    Auswahl is auswahl_liste[index], wenn index != -1 Cancel)
    """
    root = tkinter.Tk()
    root.title(title)

    auswahl = tkinter.StringVar()

    tkinter.Label(root, text="Bitte auswählen:").pack(padx=10, pady=10)

    for i, wert in enumerate(auswahl_liste):
        tkinter.Radiobutton(
            root,
            text=str(wert),
            variable=auswahl,
            value=str(wert),
        ).pack(anchor="w", padx=20)

    auswahl.set(auswahl_liste[0])

    def ok():
        root.quit()

    tkinter.Button(root, text="OK", command=ok).pack(pady=10)

    root.mainloop()

    wert = auswahl.get()
    #print(f"wert = {wert}")
    index = auswahl_liste.index(wert)
    #print(f"index = {index}")
    root.destroy()

    return int(index)
#end if
def checkbutton_dialog(auswahl_liste,title="Auswahl",nrows=10,geometry_list=None):
    """
    Auswahl is auswahl_liste[index], wenn index != -1 Cancel)
    """

    index_liste = []

    GUI_GEOMETRY_WIDTH = sdef.GUI_GEOMETRY_WIDTH_BASE
    GUI_GEOMETRY_HEIGHT = sdef.GUI_GEOMETRY_HEIGHT_BASE
    GUI_GEOMETRY_POSX = 0
    GUI_GEOMETRY_POSY = 0

    if isinstance(geometry_list, list):
        if len(geometry_list):
            GUI_GEOMETRY_WIDTH = geometry_list[0]
        if len(geometry_list) > 1:
            GUI_GEOMETRY_HEIGHT = geometry_list[1]
        if len(geometry_list) > 2:
            GUI_GEOMETRY_POSX = geometry_list[2]
        if len(geometry_list) > 3:
            GUI_GEOMETRY_POSY = geometry_list[3]

    root = tkinter.Tk()
    root.title(title)
    root.wm_geometry("%dx%d+%d+%d" % (
        GUI_GEOMETRY_WIDTH, GUI_GEOMETRY_HEIGHT, GUI_GEOMETRY_POSX, GUI_GEOMETRY_POSY))

    my_frame = customtkinter.CTkScrollableFrame(root)
    my_frame.pack(fill="both", expand=True, padx=10, pady=10)

    tkinter.Label(my_frame, text="Bitte auswählen:").pack(padx=10, pady=10)
    def ok():
        for i, ivar in enumerate(intVar_list):
            print(ivar.get())
            if ivar.get() == 1:
                index_liste.append(i)
            # end if
        # end ofr
        root.quit()

    tkinter.Button(my_frame, text="OK", command=ok).pack(pady=10)


    n = len(auswahl_liste)

    if nrows is None:
        nrows = n
    # end if

    frame_list = []
    n_frame_list = []
    while (n > 0):
        frame = tkinter.Frame(my_frame)
        frame.pack(side=tkinter.LEFT,expand=tkinter.TRUE,fill=tkinter.BOTH)
        frame_list.append(frame)
        n_frame_list.append(len(frame_list)*nrows)
        n -= nrows
    # end while


    intVar_list = []
    for i, wert in enumerate(auswahl_liste):

        for j,nframe in enumerate(n_frame_list):

            if i < nframe:
                break
            # end if
        # end if
        intVar_list.append(tkinter.IntVar())
        checkb = tkinter.Checkbutton(
            frame_list[j],
            text=str(wert),
            variable=intVar_list[i],
            onvalue=1,
            offvalue=0
        )
        checkb.pack(anchor="w", padx=10, pady=0)
    # end for



    root.mainloop()

    root.destroy()

    return index_liste
#end if
def plot_mit_radiobuttons(ddict_inp):
    """

    ddict_out = plot_mit_radiobuttons(ddict_inp)

    Erstelt mit matplotlib eib Plot mit zusätzlichen Radiobutton-abfragen

    ddict_inp["title"] = "title"
    ddict_inp["auswahl_liste"] = ["entscheidung1","entscheidung2",...]
    ddict_inp["index_default_auswahl"] = 1

    ddict_inp["plot_x_np_array"] = x-array
    ddict_inp["plot_y_np_array"] = y-array
    ddict_inp["plot_x_is_date"] = 1/0
    ddict_inp["plot_x_name"] = "namea"
    ddict_inp["plot_y_name"] = "nameb"

    ddict_inp["plo_title"] = "plot_title"
    ddict_inp["plo_x_label"] = "namex"
    ddict_inp["plot_y_label"] = "namey"
    ddict_inp["plot_legend"] = 1/0

    Ouput:

    return ddict_out
    mit
    ddict_out["index"]                        selected index von asuwahl_liste
    ddict_out["status"]                       status
    ddict_out["errtext"]                      errtext

    """

    obj = splot_class.plot_mit_radiobbutton_class(ddict_inp)

    ddict_out = {}
    ddict_out["status"] = obj.status
    ddict_out["errtext"] = obj.errtext
    ddict_out["index"] = obj.index

    del obj
    return ddict_out
# end def
def matplot_date_data(ddict_inp):
    """
    matplot_date_data(ddict_inp)

    dict_input["plotfile"] = fullfilename for png/jpg/pdf
    dict_input["show"] = True/False (default, True) to show
    dict_input["widget"] = True/False (default, True) widget mit Zeitspannenupdate
    dict_input["plot"] = ddict["rows"] = 1  (defaultwert, Anzahl der senkrechten Plots)
                         ddict["cols"] = 1  (defaultwert, Anzahl der waagrechten Plots)
                         ddict["sharex"] = False  (defaultwert, True, 'col', Für alle eine x-Achse)
                         ddict["sharey"] = False  (defaultwert, True, 'row', Für alle eine y-Achse)
                         ddict["width"] = 30 (default, Plot Breite in cm)
                         ddict["height"] = 30 (default, Plot Breite in cm)
                         ddict["hspace"] = 0.05 Anteil Zwischenraum höhe
                         ddict["wspace"] = 0.05 Anteil Zwischenraum breite
                         ddict["left"] = 0.05 in Anteilen linke Position Diagramm
                         ddict["right"] = 0.95
                         ddict["top"] = 0.9
                         ddict["bottom"] = 0.1
                         ddict["title"] = text
                         ddict["title_add_date_range"] = False (default,True)
                         ddict["subplot_list"] = [dict_subplot1, dict_subplot2, dict_subplot3] Liste von dictionaries

                         dict_subplot1["name"]   = "subplot1"  (default)
                         dict_subplot1["title"]   = "title"
                         dict_subplot1["xlabel"]   = "xname""
                         dict_subplot1["ylabel"]   = "yname"
                         dict_subplot1["height_rows"] = 1 (default, Wieviele Reihen im Verhältnis zu den anderen Diagrammen soll es einenehmen, Ganzzahl)
                         dict_subplot1["grid"] = True (default, False)
                         dict_subplot1["legend"] = "best", "upper left","upper center","upper right","center left","center","center right","lower left","lower center","lower right"
                         dict_subplot1["data_list"]   = [dict_data1, dictr_data2, ...]

                         dict_data1["xdat"] = np.array([secs1,secs2, ...])
                         dict_data1["y"]   = np.array([val1,val2, ...])
                         dict_data1["color"]   = 'k', (default,'b', 'g', 'r', 'c', 'm', 'y', 'k', 'w', ...)
                         dict_data1["linewidth"]    = 1 (default)
                         dict_data1["linestyle"]    = '-' (default, '--', '-.', ':', '')
                         dict_data1["marker"]    = '' (default, '.', 'o', 'd', 'v', '^', '>', '<', ...)
                         dict_data1["label"]    = 'linex' (default)
    """

    obj = smatplot_class.maplot_date_plot_class(ddict_inp)
    if obj.status == hdef.OKAY:
        obj.run()

    ddict_out = {}
    ddict_out["status"] = obj.status
    ddict_out["errtext"] = obj.errtext

    del obj

    return ddict_out
# end def
def matplot_get_colors_list(nowhitecolors=True,nmax=100):
    return smatplot_class.matplot_fkt.get_colors_list(nowhitecolors=nowhitecolors,nmax=nmax)
def matplot_bar(ddict_inp):
    """
    matplot_date_data(ddict_inp)

    dict_input["plotfile"] = fullfilename for png/jpg/pdf
    dict_input["show"] = True/False (default, True) to show
    dict_input["widget"] = True/False (default, True) widget mit Zeitspannenupdate
    dict_input["plot"] = ddict["title"] = text
                         ddict["xlabel"]   = "xname""
                         ddict["ylabel"]   = "yname"
                         ddict["legend"] = "best", "upper left","upper center","upper right","center left","center","center right","lower left","lower center","lower right"
                         ddict["x"] = np.array([x1,x2, ...])
                         ddict["y"]   = np.array([val1,val2, ...])
                         ddict["color"]   = 'k', (default,'b', 'g', 'r', 'c', 'm', 'y', 'k', 'w', ...)
                         ddict["label"]    = 'barxy' (default)
                         ddict["xline"]    = value wie etwa mean-Wert
                         ddict["xline_color"]   = 'k', (default,'b', 'g', 'r', 'c', 'm', 'y', 'k', 'w', ...)
                         ddict["xline_linewidth"]    = 1 (default)
                         ddict["xline_linestyle"]    = '-' (default, '--', '-.', ':', '')
                         ddict["xline_label"]    = 'xline' (default)
    """
    obj = smatplot_class.maplot_bar_class(ddict_inp)
    if obj.status == hdef.OKAY:
        obj.run()

    ddict_out = {}
    ddict_out["status"] = obj.status
    ddict_out["errtext"] = obj.errtext

    del obj
    return ddict_out
def get_tkinter_color_hexcode(color_name):
    root = Tk.Tk()
    r16, g16, b16 = root.winfo_rgb(color_name)
    root.withdraw()
    root.destroy()

    r8 = r16 // 256
    g8 = g16 // 256
    b8 = b16 // 256
    return f"#{r8:02x}{g8:02x}{b8:02x}"
# end def
if __name__ == '__main__':
    
    """

    ddict = {"abc":"Test1(abc)","def":"Test2(def)","ghi":[1,2,3,4]}
    r = modify_variable(ddict)
    liste = ["ggg","gttr","gsteke","hsvd"]
    r = modify_variable(liste)

    textrueckgabe = abfrage_text("Test\nTest2")
    print(f"{textrueckgabe = }")
    
    ddict_inp = {"abc":2,"def":"sggd","ghj":"ddd"}

    (ddict_inp,changed_key_liste) = abfrage_dict(ddict_inp, title="modify dictionary")


    ddict_inp["header_liste"] = ["Datum", "Markt", "Kosten", "Datum2", "Markt2", "Kosten2"]
    ddict_inp["data_set_lliste"] = [["1.2.2010", "Rewe", 10.15, "1.2.2010", "Rewe", 10.15]
                             , ["2.2.2010", "Penny", 20.15, "1.2.2010", "Rewe", 10.15]
                             , ["3.2.2010", "Netto", 30.15, "1.2.2010", "Rewe", 10.15]
                             , ["4.2.2010", "Lidl", 40.15, "1.2.2010", "Rewe", 10.15]
                             , ["5.2.2010", "Lidl", 50.15, "1.2.2010", "Rewe", 10.15]
                             , ["6.2.2010", "Rewe", 60.15, "1.2.2010", "Rewe", 10.15]
                             , ["7.2.2010", "Rewe", 70.15, "1.2.2010", "Rewe", 10.15]
                                        ]
    ddict_inp["title"] = 'Markt-Tabelle'
    ddict_inp["row_color_dliste"] = ['', 'grey', '', 'red','', 'grey', '', 'blue']
    ddict_inp["abfrage_liste"] = ["okay", "cancel", "end", "edit"]
    ddict_inp["auswahl_filter_col_liste"] = ["Markt", "Markt2"]
    

    ddict_out = abfrage_tabelle(ddict_inp)

    print(ddict_out.keys())
    print(f"data_set = {ddict_out['data_set']}")
    print(f"index_abfrage = {ddict_out['index_abfrage']}")
    print(f"irow_select = {ddict_out['irow_select']}")
    print(f"status = {ddict_out['status']}")
    print(f"errtext = \"{ddict_out['errtext']}\"")

    header_liste = ["Datuam", "Markt", "Kosten"]
    data_set = [["1.2.2010", "Rewe", 10.15, "1.2.2010", "Rewe", 10.15]
        , ["1.2.2010", "Rewe", 10.15, "1.2.2010", "Rewe", 10.15]
        , ["1.2.2010", "Rewe", 10.15, "1.2.2010", "Rewe", 10.15]
        , ["1.2.2010", "Rewe", 10.15, "1.2.2010", "Rewe", 10.15]
        , ["1.2.2010", "Rewe", 10.15, "1.2.2010", "Rewe", 10.15]
        , ["1.2.2010", "Rewe", 10.15, "1.2.2010", "Rewe", 10.15]
        , ["1.2.2010", "Rewe", 10.15, "1.2.2010", "Rewe", 10.15]
                ]
    # data = ['1.2.2010', 'Rewe', '10,15']
    # for i in range(100):
    #  data_set.append(data)
    
    index_data_liste = [1, 2, 3, 4, 5, 6, 7]
    
    (data_set_out, index) = abfrage_tabelle(header_liste=header_liste, data_set=data_set,
                                            data_index_liste=index_data_liste)
    
    print(data_set)
    print(data_set_out)
    
    texteingabe = []
    for i in range(30):
      texteingabe.append("ösqodh23odhodhoh")
      texteingabe.append("ABCDEFGHIJ")
      texteingabe.append("abcdefghij")
    t       = "Vorsicht"
    anzeige_text(texteingabe,title=t,textcolor='green')
    """

    import pandas as pd
    import numpy as np
    import datetime
    import hfkt_np_fkt as hnp_fkt

    df = pd.read_csv("wp_price_volume_data_DE0007164600.csv",parse_dates=["Date"],sep=';')
    print(df.head())
    print(df.tail())

    liste = df['Date'].to_list()
    date_str_liste =[datetime.datetime.strptime(htype.type_transform_direct(s,"datStr","datStrP"), "%d.%m.%Y") for s in liste]
    np_dat_array = hnp_fkt.transform_date_time_liste_in_np_dat_array_d(date_str_liste)
    np_open_array = df['Open'].to_numpy()
    np_high_array = df['High'].to_numpy()
    np_low_array = df['Low'].to_numpy()
    np_close_array = df['Close'].to_numpy()
    np_volume_array = df['Volume'].to_numpy()

    n=int(len(np_dat_array)/10)
    np_dat_array = np_dat_array[0:n]
    np_open_array = np_open_array[0:n]
    np_high_array = np_high_array[0:n]
    np_low_array = np_low_array[0:n]
    np_close_array = np_close_array[0:n]
    np_volume_array = np_volume_array[0:n]

    np_dat_array   = np_dat_array.reshape(np.prod(np_dat_array.shape))
    np_open_array   = np_open_array.reshape(np.prod(np_open_array.shape))
    np_high_array   = np_high_array.reshape(np.prod(np_high_array.shape))
    np_low_array   = np_low_array.reshape(np.prod(np_low_array.shape))
    np_close_array   = np_close_array.reshape(np.prod(np_close_array.shape))
    np_volume_array   = np_volume_array.reshape(np.prod(np_volume_array.shape))

    # fig = plt.figure(figsize=(11, 8), facecolor='lightblue')
    # gs = fig.add_gridspec(nrows=1, ncols=1)
    # ax = fig.add_subplot(gs[0:1, :])
    # ax.plot(np_dat_array, np_close_array, linestyle='solid', color='red')
    # plt.show()


    dict_data1 = {}
    dict_data1["xdat"] = np_dat_array
    dict_data1["y"] = np_close_array
    dict_data1["color"] = "k"
    dict_data1["linewidth"] = 1
    dict_data1["linestyle"] = "-"
    dict_data1["marker"] = "o"
    dict_data1["label"] = "closing"

    dict_data2 = {}
    dict_data2["xdat"] = np_dat_array
    dict_data2["y"] = np_open_array
    dict_data2["color"] = "b"
    dict_data2["linewidth"] = 2
    dict_data2["linestyle"] = "--"
    dict_data2["marker"] = ""
    dict_data2["label"] = "open"

    dict_subplot1 = {}
    dict_subplot1["name"] = "WP"
    dict_subplot1["title"] = "Zeigt den Kurs"
    dict_subplot1["xlabel"] = "Date"
    dict_subplot1["ylabel"] = "€"
    dict_subplot1["height_rows"] = 3
    dict_subplot1["legend"] = "best"
    dict_subplot1["data_list"] = [dict_data1,dict_data2]

    dict_data1 = {}
    dict_data1["xdat"] = np_dat_array
    dict_data1["y"] = np_high_array
    dict_data1["color"] = "r"
    dict_data1["linewidth"] = 1
    dict_data1["linestyle"] = "-"
    dict_data1["marker"] = ""
    dict_data1["label"] = "high"

    dict_subplot2 = {}
    dict_subplot2["name"] = "WP"
    dict_subplot2["title"] = "Zeigt den Kurs"
    dict_subplot2["xlabel"] = "Date"
    dict_subplot2["ylabel"] = "€"
    dict_subplot2["height_rows"] = 1
    dict_subplot2["data_list"] = [dict_data1]

    ddict = {}
    ddict["rows"] = 1
    ddict["cols"] = 1
    ddict["sharex"] = False
    ddict["sharey"] = False
    ddict["width"] = 30
    ddict["height"] = 20
    ddict["title"] = "Gesamtplot"
    ddict["title_add_date_range"] = True

    ddict["subplot_list"] = [dict_subplot1,dict_subplot2]

    dict_input = {}
    dict_input["plot"] = ddict

    matplot_date_data(dict_input)

    exit(0)
###################################################################
