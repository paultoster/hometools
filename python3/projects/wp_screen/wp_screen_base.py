import os, sys, datetime

t_path, _ = os.path.split(__file__)
tools_path = t_path + "\\.."
if (tools_path not in sys.path):
    sys.path.append(tools_path)
# endif

import wp_screen.wp_screen_param as wp_screen_param
# import wp_screen_gui as wp_screen_gui
import wp_screen.wp_screen_katalog as wp_screen_katalog
import wp_screen.wp_screen_sigset as wp_screen_sigset
import wp_screen.wp_screen_tab as wp_screen_tab
import wp_screen.wp_screen_plotdef as wp_screen_plotdef
import wp_screen.wp_screen_scre as wp_screen_scre
import wp_screen.wp_screen_scre_build_rawtab as wp_screen_scre_build_rawtab
import wp_screen.wp_screen_ezbzins as wp_screen_ezbzins

import wp_abfrage.wp_base as wp_abfrage_base


import tools.hfkt_def as hdef
import tools.hfkt_log as hlog
import tools.hfkt_ini as hini
import tools.sgui as sgui
import tools.sgui_protocol_class as sgui_prot


def build_log_file_name(store_path,parametername,act_time_str):
    """

    :param store_path:
    :param parametername:
    :return: log_file = build_log_file_name(store_path,parametername)
    """


    p = os.path.join(store_path,"log_"+parametername)
    if not os.path.exists(p):
        os.makedirs(p)
    # end if

    log_file = os.path.join(p,"log_"+parametername+"_"+act_time_str+".log")
    return log_file
# end def
class WPScreen:
    """

    """

    def __init__(self,base_path:str,log_obj=None) -> None:

        self.status = hdef.OKAY
        self.errtext = ""
        self.infotext = ""


        self.kat: dict = {
                    "katalog_liste": [],
                    "katalog_liste_filename":"",
                    "katalog_liste_jsonobj": None,
                    "katalog": "",
                    "katalog_gruppe_isin_dict": {},
                    "katalog_gruppe_isin_dict_filename": "",
                    "katalog_gruppe_isin_dict_jsonobj":None}

        self.sig: dict = {
                    "sigset_liste": [],
                    "sigset_liste_filename": "",
                    "sigset_liste_jsonobj": None,
                    "sigset": "",
                    "sigset_dict": {},
                    "sigset_dict_filename": "",
                    "sigset_dict_jsonobj": None,
                    "sigset_werte_dict_liste": {},
                    "sigset_signaldef_liste": {}   }
        self.tab: dict = {
                    "tab_liste": [],
                    "tab_liste_filename": "",
                    "tab_liste_jsonobj": None,
                    "tab": "",
                    "tab_dict": {},
                    "tab_dict_filename": "",
                    "tab_dict_jsonobj": None,
                    "tab_werte_dict_liste": {}}
        self.scre: dict = {
                    "scre_liste": [],
                    "scre_liste_filename": "",
                    "scre_liste_jsonobj": None,
                    "scre":"",
                    "scre_dict": {},
                    "scre_dict_filename": "",
                    "scre_dict_jsonobj": None,
                    "scre_werte_dict_liste": {},
                    "scre_isin_dataclass_filename_dict": {},
                    "ttable_raw": None,
                    "ttable": None,
                    "ttable_index_sorted_liste": [],
                    "ttable_name_notsorted_liste": [],
                    "color_dict_liste": [],
                    "active_screen_dict_dict_jsonobj":None,
                    "active_screen_dict_dict":{}}
        self.plot: dict = {
                    "plotdef_liste": [],
                    "plotdef_liste_filename": "",
                    "plotdef_liste_jsonobj": None,
                    "plotdef": "",
                    "plotdef_dict": {},
                    "plotdef_dict_filename": "",
                    "plotdef_dict_jsonobj": None,
                    "plotdef_werte_dict_liste": {},
                    "plotdef_signaldef_liste": {}   }

        self.act_time_str = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.ini_file = os.path.join(base_path, "wp.ini")

        # Parameter
        self.par = wp_screen_param.Param()

        # Ini
        self.ini = hini.get_section_of_ini_file(self.ini_file, "wp_screen", ("@base_path@", base_path),
                                                self.par.INI_DICT_PROOF_LISTE)

        if hini.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"WPScreen: ini-error: {hini.get_errtext()}"
            hini.reset_status()
            print(self.errtext)
            return
        # end if

        # Gui
        self.gui = sgui_prot.SguiProtocol()


        # Log-File start ---------------
        if log_obj is None:
            log_file = build_log_file_name(self.ini["store_path"], "wp_screen", self.act_time_str)
            self.log = hlog.log(log_file=log_file, consol_func=True, log_window=False)
        else:
            self.log = log_obj
        # end if
        self.log_file_name = self.log.get_logfilename()



        # wp_abfrage
        self.wpfunc = wp_abfrage_base.WPData(base_path=base_path,
                                             log_obj=self.log)

        if self.wpfunc.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = self.wpfunc.get_errtext()
            self.wpfunc.reset_status()
            print(self.errtext)
            return
        # end if

        # setup katalog
        self.katalog_set()
        if self.status != hdef.OKAY:
            sgui.anzeige_text(self.errtext, textcolor='red')
            exit(1)
        # end if

        # setup sigset
        self.sigset_set()
        if self.status != hdef.OKAY:
            sgui.anzeige_text(self.errtext, textcolor='red')
            exit(1)
        # end if

        # setup tab
        self.tab_set()
        if self.status != hdef.OKAY:
            sgui.anzeige_text(self.errtext, textcolor='red')
            exit(1)
        # end if

        # setup plot
        self.plot_set()
        if self.status != hdef.OKAY:
            sgui.anzeige_text(self.errtext, textcolor='red')
            exit(1)
        # end if

        # setup scre
        self.scre_set()
        if self.status != hdef.OKAY:
            sgui.anzeige_text(self.errtext, textcolor='red')
            exit(1)
        # end if
        return
    # end def
    def get_status(self):
        return self.status
    # end def
    def get_errtext(self):
        return self.errtext
    # end def
    def get_infotext(self):
        return self.infotext
    # end def
    def reset_status(self):
        self.status = hdef.OKAY
        self.errtext = ""
        self.infotext = ""
        return
    # end def
    def __del__(self) -> None:
        if hasattr(self, "log_file_name"):
            print(f"Siehe logfile: {self.log_file_name}")

        # close log-file
        self.log.close()

        # close protokoll
        self.gui.save()

        return
    # end def
    def katalog_set(self):
        """
        setup katalog

        """
        wp_screen_katalog.katalog_set(self)

        if wp_screen_katalog.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_katalog.katalog_set(wp_obj) errtext = {wp_screen_katalog.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if
        return
    # end def
    def get_katalog_gruppe_isin_dict(self,katalog):
        """
        Gibt das dict für einen bestimmten katalog zurück
        """
        if katalog in self.kat["katalog_liste"]:
            self.kat["katalog"] = katalog

            wp_screen_katalog.katalog_gruppe_isin_dict_read(self)

            if wp_screen_katalog.get_status() != hdef.OKAY:
                self.status = hdef.NOT_OKAY
                self.errtext = f"Error wp_screen_katalog.wp_screen_katalog_read_dict({katalog}) errtext = {wp_screen_katalog.get_errtext()}"
                self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
                self.kat["katalog_gruppe_isin_dict"] = {}
            # end if
        else:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_katalog.wp_screen_katalog_read_dict({katalog}) errtext = katalog nicht vorhanden"
            self.kat["katalog_gruppe_isin_dict"] = {}
        # end if
        return self.kat["katalog_gruppe_isin_dict"]
    # end if
    def add_katalog_gruppe_isin_dict(self,katalogname,katalog):
        """
        add from extern a new katlog, if exist overwrite
        """
        wp_screen_katalog.add_gruppe_isin_dict(self,katalogname,katalog)

        if len(wp_screen_katalog.get_infotext()):
            self.infotext = wp_screen_katalog.get_infotext()
        # end if

        if wp_screen_katalog.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_katalog.add_gruppe_isin_dict({katalogname},{katalog}) errtext = {wp_screen_katalog.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if

        wp_screen_katalog.reset_status()

        return
    # end def
    def sigset_set(self):

        wp_screen_sigset.sigset_set(self)
        if wp_screen_sigset.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_sigset.sigset_set(wp_obj) errtext = {wp_screen_sigset.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if
        return
    # end def
    def add_sigset_dict(self,sigsetname,sigset):
        """
        add from extern a new sigset, if exist overwrite
        """
        wp_screen_sigset.add_dict(self,sigsetname,sigset)

        if len(wp_screen_sigset.get_infotext()):
            self.infotext = wp_screen_sigset.get_infotext()
        # end if

        if wp_screen_sigset.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_sigset.add_sigset_dict({sigsetname},{sigset}) errtext = {wp_screen_sigset.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if

        wp_screen_sigset.reset_status()

        return
    # end def
    def tab_set(self):

        wp_screen_tab.tab_set(self)
        if wp_screen_tab.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_tab.tab_set(wp_obj) errtext = {wp_screen_tab.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if
        return
    # end def
    def add_tab_dict(self,tabname,tabdict):
        """
        add from extern a new tab, if exist overwrite
        """
        wp_screen_tab.add_dict(self,tabname,tabdict)

        if len(wp_screen_tab.get_infotext()):
            self.infotext = wp_screen_tab.get_infotext()
        # end if

        if wp_screen_tab.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_sigset.add_sigset_dict({tabname},{tabdict}) errtext = {wp_screen_tab.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if

        wp_screen_tab.reset_status()

        return
    # end def
    def plot_set(self):

        wp_screen_plotdef.plotdef_set(self)
        if wp_screen_plotdef.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_plotdef.plotdef_set(wp_obj) errtext = {wp_screen_plotdef.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if
        return
    # end def
    def scre_set(self):

        wp_screen_scre.scre_set(self)
        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_tab.tab_set(wp_obj) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if
        return
    # end def
    def get_scre_liste(self):

        return wp_screen_scre.get_scre_name_list(self)
    # end def
    def add_scre_dict(self,screname,scredict):
        """
        add from extern a new tab, if exist overwrite
        """
        wp_screen_scre.add_dict(self,screname,scredict)

        if len(wp_screen_scre.get_infotext()):
            self.infotext = wp_screen_scre.get_infotext()
        # end if

        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_sigset.add_sigset_dict({screname},{scredict}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
        # end if

        wp_screen_scre.reset_status()

        return
    # end def
    def execute_update_scre_sigset(self,
                          scre_name=None,
                          end_dat=None,
                          build_always_new_sigset=False,
                          no_scre_name=None):
        """
        scre_name = None  welchen scre-Namen benutzen None: alle
        end_dat = None  Enddatum, wenn aktuell dann None
        build_always_new_sigset = False, sollen die Signale sigset neu gebildet werden
        no_scre_name= None, welche scre-Names sollen nicht bearbeitet werden

        """
        if scre_name is None:
            scre_name_liste = wp_screen_scre.get_scre_name_list(self)
            if wp_screen_scre.get_status() != hdef.OKAY:
                self.status = hdef.NOT_OKAY
                self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
                self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
                wp_screen_scre.reset_status()
                return
            # end if
        elif isinstance(scre_name, list):
            scre_name_liste = scre_name
        else:
            scre_name_liste = [scre_name]
        # end if

        if no_scre_name is not None:
            if isinstance(no_scre_name, list):
                no_scre_name_liste = no_scre_name
            else:
                no_scre_name_liste = [no_scre_name]
            # end if

            for no_scre_name in no_scre_name_liste:
                n = len(scre_name_liste)
                for i,scre_name in enumerate(reversed(scre_name_liste)):
                    j = n-i-1
                    if no_scre_name == scre_name:
                        del scre_name_liste[j]
                    # end if
                # end for
            # end for
        # end if

        for scre_name in scre_name_liste:

            wp_screen_scre.setup_scre_name(self,scre_name)

            if wp_screen_scre.get_status() != hdef.OKAY:
                self.status = hdef.NOT_OKAY
                self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
                self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
                wp_screen_scre.reset_status()
                return
            # end if

            if end_dat is not None:

                wp_screen_scre.proof_end_dat_of_wp(self,scre_name, self.scre["scre_dict"],end_dat)

                if wp_screen_scre.get_status() != hdef.OKAY:
                    self.status = hdef.NOT_OKAY
                    self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
                    self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
                    wp_screen_scre.reset_status()
                    return
                # end if
            # end fi

            wp_screen_scre.scre_build_sigset(self, scre_name, self.scre["scre_dict"],build_always_new_sigset)
            if wp_screen_scre.get_status() != hdef.OKAY:
                self.status = hdef.NOT_OKAY
                self.errtext = f"Error wp_screen_base.build_scre_sigset({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
                self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
                wp_screen_scre.reset_status()
                return
            # end if
        # end for

        return
    # end def
    def get_scre_sigset_np_array(self,
                                 scre_name,
                                 isin,
                                 value_name):
        """
        Für einen screen_name aus dem katalog wird das datum array und
        das value array mit dem Namen value_name zurückgegeben
        """

        wp_screen_scre.setup_scre_name(self, scre_name)

        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.get_scre_sigset_np_array({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return (None,None)
        # end if

        katalog = self.scre["scre_dict"][self.par.SCRE_KATALOG]
        isin_liste = wp_screen_katalog.get_katalog_isin_liste(self, katalog)

        if isin not in isin_liste:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.get_scre_sigset_np_array({scre_name}) isin = {isin} not found in katalag: {katalog}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            return (None,None)
        # end if

        np_data_obj = wp_screen_scre_build_rawtab.get_np_data_obj(self,
                                                                  isin)

        if np_data_obj is None:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.get_scre_sigset_np_array({scre_name}) errtext = {wp_screen_scre_build_rawtab.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre_build_rawtab.reset_status()
            return (None,None)
        # end if

        np_dat_array = np_data_obj.get_data("Datum")
        if np_dat_array is None:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.get_scre_sigset_np_array({scre_name}) isin = {isin} no found in np_data_obj.{"Datum"}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            return (None,None)
        # end if
        np_value_array = np_data_obj.get_data(value_name)
        if np_value_array is None:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.get_scre_sigset_np_array({scre_name}) isin = {isin} no found in np_data_obj.{value_name}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            return (None,None)
        # end if

        return (np_dat_array,np_value_array)
    # end def
    def build_scre_rawtable(self,scre_name, dat = -1,days_wp_exit = -1):
        """
        scre_name:  Name des ausgewählten sreens, muss hier angelegt sein
        dat: Datum für Tabelle erstellen in secs
        days_wp_exit: Anzahl Tage die der WP schon existieren soll
        return raytable = self.build_scre_rawtable(scre_name, dat)

        """

        wp_screen_scre.setup_scre_name(self,scre_name)

        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return
        # end if

        rawtable = wp_screen_scre.scre_build_rawtable(self, self.scre["scre_dict"],dat,days_wp_exit)

        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.scre_build_rawtable({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return
        # end if
        return rawtable
    # end def
    def build_scre_table_and_colortable(self, scre_name,dat = -1,days_wp_exit = -1):

        """
        scre_name:  Name des ausgewählten sreens, muss hier angelegt sein
        dat: Datum für Tabelle erstellen in secs
        days_wp_exit: Anzahl Tage die der WP schon existieren soll
        return (ttable,color_dict_liste) ) = self.build_scre_table_and_colortable(scre_name, dat)

        """

        wp_screen_scre.setup_scre_name(self,scre_name)

        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return (None, None)
        # end if

        # build rawtable
        wp_screen_scre.scre_build_rawtable(self, self.scre["scre_dict"],dat,days_wp_exit)

        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.scre_build_rawtable({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return (None, None)
        # end if

        # build fmttable
        wp_screen_scre.scre_build_fmttable(self, self.scre["scre_dict"])
        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"scre_command build: Error in scre_build \n errtext = {wp_screen_scre.get_errtext()}"
            wp_screen_scre.reset_status()
            return (None, None)
        # end if


        return (self.scre["ttable"],self.scre["color_dict_liste"])
    # end def
    def build_scre_excel_table(self,
                               scre_name = None,
                               end_dat = None,
                               build_always_new_sigset = False,
                               no_scre_name = None):


        self.execute_update_scre_sigset(scre_name=scre_name,
                                        end_dat=end_dat,
                                        build_always_new_sigset=build_always_new_sigset,
                                        no_scre_name=no_scre_name)

        if scre_name is not None:
            if isinstance(scre_name, str):
                scre_name_liste = [scre_name]
            else:
                scre_name_liste = scre_name
        else:
            scre_name_liste = self.get_scre_liste()
        # end if

        if end_dat is None:
            dat = -1
        else:
            dat = end_dat
        # end if

        if no_scre_name is None:
            no_scre_name_list = []
        else:
            if isinstance(scre_name, str):
                no_scre_name_list = [no_scre_name]
            else:
                no_scre_name_list = no_scre_name
            # end if
        # end if

        for scre_name in scre_name_liste:

            if scre_name not in no_scre_name_list:

                (_,_) = self.build_scre_table_and_colortable(scre_name, dat=dat, days_wp_exit=-1)

                if self.get_status() != hdef.OKAY:
                    self.errtext = f"build_scre_excel_table: Error in scre_table_build \n errtext = {self.get_errtext()}"
                    return
                # end if

                excel_filename = wp_screen_scre.build_table_excel_file(self)

                if wp_screen_scre.get_status() != hdef.OKAY:
                    self.status = hdef.NOT_OKAY
                    self.errtext = f"build_scre_excel_table: Error in build_table_excel_file \n errtext = {wp_screen_scre.get_errtext()}"
                    wp_screen_scre.reset_status()
                    return
                else:
                    self.log.write_info(f"Für scre-name: {scre_name} wurde excel-file: {excel_filename} erstellt")
                # end if
            # end if
        # end for

        return
    # end def
    def build_ezbzins_sigset(self):
        """

        (status,errtext) = self.build_ezbzins_sigset()

        """

        wp_screen_ezbzins.build_ezbzins_sigset(self)

        if wp_screen_ezbzins.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.build_ezbzins_sigset() errtext = {wp_screen_ezbzins.get_errtext()}"
            wp_screen_ezbzins.reset_status()
        # end if

        if len(wp_screen_ezbzins.get_infotext()):
            self.infotext = wp_screen_ezbzins.get_infotext()
            wp_screen_ezbzins.reset_status()
        # end if
        return
    # end def
    def get_ezbzins(self,dat):
        """

        """
        ezbzins = wp_screen_ezbzins.get_ezbzins(self,dat)

        if wp_screen_ezbzins.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.build_ezbzins_sigset() errtext = {wp_screen_ezbzins.get_errtext()}"
            wp_screen_ezbzins.reset_status()
        # end if
        return ezbzins
    # end def
    def getArrayFromSigSet(self,
                           isin,
                           scre_name,
                           sig_name,
                           datstart,
                           datend):

        wp_screen_scre.setup_scre_name(self,scre_name)

        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return None
        # end if

        np_array = wp_screen_scre.scre_get_array_from_sigset(self,
                                                             isin,
                                                             scre_name,
                                                             sig_name,
                                                             datstart,
                                                             datend)
        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return None
        # end if
        return np_array
    # end def
    def getMaxMinFromSigSet(self,
                            isin,
                            scre_name,
                            sig_name,
                            datstart,
                            datend):
        """
        (status, errtext, KursMin, KursMax) = self.getMaxMinFromSigSet(isin,scre_name,sig_name,datstart,datend)
        """

        wp_screen_scre.setup_scre_name(self,scre_name)

        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return (None,None)
        # end if

        (valmin,valmax) = wp_screen_scre.scre_get_min_max_from_sigset(self,isin,scre_name,sig_name,datstart,datend)


        if wp_screen_scre.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wp_screen_base.setup_scre_name({scre_name}) errtext = {wp_screen_scre.get_errtext()}"
            self.log.write_err(self.errtext, screen=self.par.LOG_SCREEN_OUT)
            wp_screen_scre.reset_status()
            return (None,None)
        # end if
        return (valmin,valmax)
    # end def
    def execute_WP_update(self):
        """
        run WP update inclusive indices
        """


        (status, errtext, infotext) = self.wpfunc.update_indices()

        if len(infotext):
            self.infotext = f"Info wb_obj.update_indices() \n infotext = {infotext}"
            self.log.write_info(self.infotext)
        # end if

        if status != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wb_obj.update_indices() \n errtext = {errtext}"
            self.log.write_err(self.errtext)
        # end if

        (status, errtext, infotext) = self.wpfunc.update_price_volume()

        if len(infotext):
            self.infotext = f"Info wb_obj.update_price_volume() \n infotext = {infotext}"
            self.log.write_info(self.infotext)
        # end if

        if status != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = f"Error wb_obj.update_price_volume() \n errtext = {errtext}"
            sgui.anzeige_text(self.errtext, textcolor='red')
            self.log.write_err(self.errtext)
        # end if

        return
    # end def

