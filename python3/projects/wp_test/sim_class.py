import os, sys
import datetime

t_path, _ = os.path.split(__file__)
tools_path = t_path + "\\.."
if (tools_path not in sys.path):
    sys.path.append(tools_path)
# endif

import tools.hfkt_def as hdef
import tools.hfkt_log as hlog
import tools.hfkt_type as htype
import tools.hfkt_np_calc as hnpcalc

import wp_test.sim_par_class as sim_par_class
import wp_test.konto_class as konto_class
import wp_test.trigger_datum_class as trigger_datum_class
import wp_test.sim_data_class as sim_data_class
import wp_test.sim_pruef_class as sim_pruef_class
import wp_test.sim_ergebnis_class as sim_ergebnis_class

class WPSim:
    """

    """

    def __init__(self,
                 wpscrefunc,
                 parstruct,
                 log_obj=None) -> None:

        # Log-File start
        # ---------------
        if log_obj is None:
            self.log = hlog.log(consol_func=True, log_window=False)
        else:
            self.log = log_obj
        # end if
        self.log_file_name = self.log.get_logfilename()

        self.Parobj = sim_par_class.WPSimPar(parstruct)

        # Prüf Datum (Prüfen der anlage)
        #-------------------------------
        self.PruefDatumtObj = trigger_datum_class.WPTriggerDatum(self.Parobj.StartDat_datetime,
                                                                 self.Parobj.EndDat_datetime,
                                                                 self.Parobj.ErsterTagPruefung,
                                                                 self.Parobj.WiederholTagPruefung)

        if self.PruefDatumtObj.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = self.PruefDatumtObj.get_errtext()
            self.PruefDatumtObj.reset_status()
            return
        # end if

        # Ergebnis Datum (Zwischergebnis produzieren)
        #--------------------------------------------
        self.ErgebnisDatumtObj = trigger_datum_class.WPTriggerDatum(self.Parobj.StartDat_datetime,
                                                                    self.Parobj.EndDat_datetime,
                                                                    self.Parobj.ErsterTagErgebnis,
                                                                    self.Parobj.WiederholTagErgebnis)

        if self.ErgebnisDatumtObj.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = self.ErgebnisDatumtObj.get_errtext()
            self.ErgebnisDatumtObj.reset_status()
            return
        # end if

        # Zinsabrechnung Datum
        #--------------------------------------------
        self.ZinsAbrechnungDatumtObj = trigger_datum_class.WPTriggerDatum(self.Parobj.StartDat_datetime,
                                                                          self.Parobj.EndDat_datetime,
                                                                          self.Parobj.ErsterTagZinsAbrechnung,
                                                                          self.Parobj.WiederholTagZinsAbrechnung)

        if self.ZinsAbrechnungDatumtObj.get_status() != hdef.OKAY:
            self.status = hdef.NOT_OKAY
            self.errtext = self.ZinsAbrechnungDatumtObj.get_errtext()
            self.ZinsAbrechnungDatumtObj.reset_status()
            return

        # end if


        # Daten-Objekt bilden
        #---------------------
        self.DataObj = sim_data_class.WPData(wpscrefunc, self.Parobj)

        if self.Parobj.get_status() != hdef.OKAY:
            return
        # end if

        # Konto erstellen
        #-----------------
        self.KontoObj = konto_class.WPKonto(self.Parobj,
                                            self.DataObj)

        if self.Parobj.get_status() != hdef.OKAY:
            return
        # end if

        # Pruef
        #-----
        self.PruefObj = sim_pruef_class.WPPruef(wpscrefunc,
                                                self.Parobj,
                                                self.DataObj,
                                                self.KontoObj)

        if self.Parobj.get_status() != hdef.OKAY:
            return
        # end if

        # Ergebnis
        #---------
        self.ErgebnisObj = sim_ergebnis_class.WPErg(self.Parobj,
                                                   self.DataObj,
                                                   self.KontoObj)
        # Anfangszustand eintragen
        self.ErgebnisObj.update()

        if self.Parobj.get_status() != hdef.OKAY:
            return
        # end if

        return
    # end def
    def get_status(self):
        return self.Parobj.status
    # end def
    def get_errtext(self):
        return self.Parobj.errtext
    # end def
    def get_infotext(self):
        return self.Parobj.infotext
    # end def
    def reset_status(self):
        self.Parobj.reset_status()
        return
    # end def
    def run(self):

        self.DataObj.AktDat_datetime += datetime.timedelta(days=1)

        while self.DataObj.AktDat_datetime != self.Parobj.EndDat_datetime:

            # Trigger
            #--------
            pruefTrigger    = self.PruefDatumtObj.triggerStatus(self.DataObj.AktDat_datetime)
            ergebnisTrigger = self.ErgebnisDatumtObj.triggerStatus(self.DataObj.AktDat_datetime)
            zinsabrechnungTrigger = self.ZinsAbrechnungDatumtObj.triggerStatus(self.DataObj.AktDat_datetime)

            # Daten updaten
            #--------------
            self.DataObj.update()

            # Zinsänderung überprüfen
            self.KontoObj.KontoZins.AktuallisiereZins(self.DataObj.AktDat_datetime,
                                                      self.DataObj.AktZins_float)

            # Zinsabrechnung
            if zinsabrechnungTrigger:
                print(f"          zinsTrigger: {self.DataObj.AktDat_datetime.strftime("%d.%m.%Y,}")}")

                self.KontoObj.MacheZinsAbrechnung()

                # Trigger neu setzen
                self.ZinsAbrechnungDatumtObj.setNextTriggerDay()
            # end if

            # if self.DataObj.AktDat_datetime.year >= 2010:
            #     a = 0
            # # end if

            # Stopploss
            if self.Parobj.WPUseStopLoss:

                self.PruefObj.pruefe_stoploss()
            # endif

            # Pruefen
            if pruefTrigger:

                print(f"          pruefTrigger: {self.DataObj.AktDat_datetime.strftime("%d.%m.%Y,}")}")

                # screener updaten
                # -----------------
                self.DataObj.update_scre()
                # end if


                # Prüfung durch führen
                #---------------------
                self.PruefObj.update()
                if self.Parobj.status != hdef.OKAY:
                    return
                self.PruefDatumtObj.setNextTriggerDay()
            # end if

            # Ergebnis
            #-----------
            if ergebnisTrigger:
                print(f"          {self.Parobj.SimName} ergebnisTrigger: {self.DataObj.AktDat_datetime.strftime("%d.%m.%Y,}")}")
                self.ErgebnisObj.update()
                self.ErgebnisDatumtObj.setNextTriggerDay()
            # end if

            # Update den Tag
            self.DataObj.AktDat_datetime += datetime.timedelta(days=1)
        # end while

        return
    # end def
    def ergebnis(self):

        self.ErgebnisObj.update(ZwischenErgebnisFlag=False)
        self.ErgebnisObj.erstelleErgebnisse()

        return
    # end def
    def get_ferror(self):
        return self.ErgebnisObj.get_ferror()
    # end def


