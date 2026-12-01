import pandas as pd
import numpy as np
import datetime
import os,sys
import matplotlib.pyplot as plt
import math
# from matplotlib.dates import DateFormatter, AutoDateFormatter, date2num
from matplotlib.dates import DateFormatter,num2date
from matplotlib.widgets import TextBox


import copy

t_path, _ = os.path.split(__file__)
if( t_path == os.getcwd() ):

  import hfkt_type as htype
  import hfkt_def  as hdef
  import hfkt_np_fkt  as hnp_fkt
  import sgui_matplot_date_data_fkt as matplot_fkt
else:
  p_list     = os.path.normpath(t_path).split(os.sep)
  if( len(p_list) > 1 ): p_list = p_list[ : -1]
  t_path = ""
  for i,item in enumerate(p_list): t_path += item + os.sep
  if( os.path.normpath(t_path) not in sys.path ): sys.path.append(t_path)

  from tools import hfkt_type as htype
  from tools import hfkt_def  as hdef
  from tools import hfkt_np_fkt as hnp_fkt
  from tools import sgui_matplot_date_data_fkt as matplot_fkt
#endif--------------------------------------------------------------------------

class maplot_date_plot_class:
    """
    Plotten eine Diagramms mit mehreren zeitreihen

    dict_input["plotfile"] = fullfilename for png/jpg/pdf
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

                         dict_plot["height_rows_sum"] errechnet
                         dict_plot["first_date_time"] errechnet
                         dict_plot["last_date_time"] errechnet

                         dict_subplot1["name"]   = "subplot1"  (default)
                         dict_subplot1["title"]   = "title"
                         dict_subplot1["xlabel"]   = "xname""
                         dict_subplot1["ylabel"]   = "yname"
                         dict_subplot1["height_rows"] = 1 (default, Wieviele Reihen im Verhältnis zu den anderen Diagrammen soll es einenehmen, Ganzzahl)
                         dict_subplot1["grid"] = True (default, False)
                         dict_subplot1["legend"] = "upper left","upper center","upper right","center left","center","center right","lower left","lower center","lower right"
                         dict_subplot1["data_list"]   = [dict_data1, dictr_data2, ...]

                         dict_subplot1["first_date_time"] errechnet
                         dict_subplot1["last_date_time"] errechnet

                         dict_data1["xdat"] = np.array([secs1,secs2, ...])
                         dict_data1["y"]   = np.array([val1,val2, ...])
                         dict_data1["color"]   = 'k', (default,'b', 'g', 'r', 'c', 'm', 'y', 'k', 'w', ...)
                         dict_data1["linewidth"]    = 1 (default)
                         dict_data1["linestyle"]    = '-' (default, '--', '-.', ':', '')
                         dict_data1["marker"]    = '' (default, '.', 'o', 'd', 'v', '^', '>', '<', ...)
                         dict_data1["label"]    = 'linex' (default)

                         dict_data1["n"]        errechnet
                         data_dict["xdate_time"] errechnet

    """

    def __init__(self, dict_input):
        """
        """
        self.status = hdef.OKAY
        self.errtext = ""

        self.buffer_subplot_title_list = []
        self.zoom_dict = {"subplotindex":None,
                          "xmin":None,
                          "xmax":None,
                          "ymin":None,
                          "ymax":None}

        # Check dictionary plot from input
        #---------------------------------
        self.dict_input = dict_input
        (self.status,self.errtext,self.plot_dict) = matplot_fkt.check_dict_plot(self.dict_input)
        if self.status != hdef.OKAY:
            return

        # Build date-time
        (self.status,self.errtext,self.plot_dict) = matplot_fkt.build_date_time(self.plot_dict)
        if self.status != hdef.OKAY:
            return



        # Figure setting
        fig = plt.figure(figsize=(self.plot_dict["width"] , self.plot_dict["height"] ), facecolor='lightblue')


        gs = fig.add_gridspec(nrows=self.plot_dict["height_rows_sum"],ncols=1,
                              hspace=self.plot_dict["hspace"],wspace=self.plot_dict["wspace"],
                              left=self.plot_dict["left"],right=self.plot_dict["right"],
                              top=self.plot_dict["top"],bottom=self.plot_dict["bottom"])

        if len(self.plot_dict["title"]):
            tt = self.plot_dict["title"]
            if self.plot_dict["title_add_date_range"]:
                tt += f" ({self.plot_dict["first_date_time"].strftime("%d.%m.%Y")}-{self.plot_dict["last_date_time"].strftime("%d.%m.%Y")})"
            # end if

            fig.suptitle(tt, fontsize=16)


        # locator = AutoDateLocator()
        irow0 = 0
        irow1 = 0
        self.buffer_subplot_title_list = []
        for i,subplot_dict in enumerate(self.plot_dict["subplot_list"]):
            irow1 += subplot_dict["height_rows"]
            ax = fig.add_subplot(gs[irow0:irow1,:])
            irow0 += subplot_dict["height_rows"]
            irow1 = irow0

            #ax.xaxis.set_major_formatter(DateFormatter('%d.%m.%Y'))
            #ax.xaxis.set_major_locator(DayLocator(interval=5))

            # Plotting
            for j, data_dict in enumerate(subplot_dict["data_list"]):


                #xarray = pd.to_datetime(data_dict["xdate_str"]).strftime('%d.%m.%Y')

                # ax.plot(data_dict["xdat"], data_dict["y"], linestyle='solid', color='black',marker="o")
                ax.plot(data_dict["xdate_time"],                         # data_dict["xdate_str"],
                        data_dict["y"],
                        linestyle=data_dict["linestyle"],
                        marker=data_dict["marker"],
                        linewidth=data_dict["linewidth"],
                        color=data_dict["color"],
                        label=data_dict["label"])


            # end for
            ax.grid(subplot_dict["grid"])
            ax.xaxis.set_major_locator(plt.MaxNLocator(20))
            ax.xaxis.set_major_formatter(DateFormatter('%d.%m.%Y'))

            if len(subplot_dict["title"]):
                ax.set_title(subplot_dict["title"])
            else:
                ax.set_title(f"subplot{i}")
            # end if
            while ax.get_title() in self.buffer_subplot_title_list:
                ax.set_title(ax.get_title()+"_") # Damit eigener Name
            # end while
            self.buffer_subplot_title_list.append(ax.get_title())

            if len(subplot_dict["xlabel"]):
                ax.set_xlabel(subplot_dict["xlabel"])
            if len(subplot_dict["ylabel"]):
                ax.set_ylabel(subplot_dict["ylabel"])
            if len(subplot_dict["legend"]):
                ax.legend(loc=subplot_dict["legend"])

            ax.callbacks.connect('xlim_changed', self.callback_zoom)
            ax.callbacks.connect('ylim_changed', self.callback_zoom)

            subplot_dict["ax"] = ax
            self.plot_dict["subplot_list"][i] = subplot_dict
        # end for

        try:
           fig.autofmt_xdate()  # Datum drehen/ausrichten
        except:
            pass

        if dict_input["widget"]:
            # Textbox
            # 10T                     :       plotte die letzten 10 tage
            # 2M                      :       plotte die letzten 2 Monate
            # 2025                    :       plotte das Jahr 2025
            # 10.2026                 :       plotte das den Monat Okt 2026
            # 1.10.2026-31.11.2026    :       Plotte den zeitbereich
            # 1.10.2026-200T          :       Plotte von 1.10.2026 200 Tage
            # 1.10.2026-2M            :       Plotte von 1.10.2026 2 Monate
            self.axtextbox = fig.add_axes([0.5, 0.9, 0.5, 0.05])

            self.textbox = TextBox(self.axtextbox,'x:nT(,nM,J,M.J,T.M.J-T.M.J,T.M.J-nT,T.M.J-nM);y:yminmax(1,-10,10)|yminmax(2,-1,1)',initial='')
            self.textbox.on_submit(self.callback_change)

        # end if

    def callback_change(self,event):

        (xtext,ytext,zoom) = matplot_fkt.split_x_y_text(event)

        if (zoom is not None) and (self.zoom_dict["subplotindex"] is not None):
            for i,subplot_dict in enumerate(self.plot_dict["subplot_list"]):

                self.set_limits_subplot(i,subplot_dict)

            # end for
            plt.draw()
            self.zoom_dict["subplotindex"] = None
        # end if

        if xtext is not None:

            (status,start_date_time,end_date_time) = matplot_fkt.detect_change_date_range(xtext,
                                                                                          self.plot_dict["first_date_time"],
                                                                                          self.plot_dict["last_date_time"])

            if (status == hdef.OKAY) and (start_date_time is not None) and (end_date_time is not None):

                start_date_time_np = np.datetime64(start_date_time).astype('datetime64[s]')
                end_date_time_np = np.datetime64(end_date_time).astype('datetime64[s]')

                for subplot_dict in self.plot_dict["subplot_list"]:
                    subplot_dict["ax"].set_xlim(start_date_time_np,end_date_time_np)
                # end for
                plt.draw()
        # end if
        if ytext is not None:

            yliste = ytext.split("|")

            for yytext in yliste:

                (flag,isubplot,ymin,ymax) = matplot_fkt.detect_yminmax(yytext)

                if flag and (isubplot >= 0) and (isubplot < len(self.plot_dict["subplot_list"])):

                    subplot_dict = self.plot_dict["subplot_list"][isubplot]
                    subplot_dict["ax"].set_ylim(ymin, ymax)
                # end if

                # end if
            # end for

            plt.draw()
        # end if
        if len(event) == 0:
            for subplot_dict in self.plot_dict["subplot_list"]:
                subplot_dict["ax"].relim()
                subplot_dict["ax"].autoscale()
            # end for

            plt.draw()
        # end if


        return
    # end def
    def set_limits_subplot(self,index,subplot_dict):

        # Nur die nicht dezoomten diagramme nachziehen
        if index != self.zoom_dict["subplotindex"]:

            subplot_dict["ax"].set_xlim(self.zoom_dict["xmin"],self.zoom_dict["xmax"])

            (ymin,ymax) = self.find_ymin_ymax_subplot(subplot_dict["data_list"],
                                                      self.zoom_dict["xmin"],
                                                      self.zoom_dict["xmax"])

            delta = ymax - ymin
            if delta < 10.:
                delta = 1.
            elif delta < 100.:
                delta = 10.
            elif delta < 1000.:
                delta = 100.
            else:
                delta = 1000.
            # end if
            (ypmin, ypmax) = self.scale_limits_for_plot(ymin, ymax, delta)

            subplot_dict["ax"].set_ylim(ypmin,ypmax)
        # end if
        return
    # end def
    def find_ymin_ymax_subplot(self,data_list,xmin,xmax):
        """
                    (ymin,ymax) = self.find_ymin_ymax_subplot(subplot_dict["data_list"],
                                                      self.zoom_dict["xmin"],
                                                      self.zoom_dict["xmax"])
        """
        ymin,ymax = 0.0,0.0
        for j, data_dict in enumerate(data_list):


            xmin_dt64 = np.datetime64(num2date(xmin).replace(tzinfo=None))
            xmax_dt64 = np.datetime64(num2date(xmax).replace(tzinfo=None))

            (ifirst, ilast) = hnp_fkt.find_datetime_range_in_np_array(data_dict["xdate_time"],
                                                                      xmin_dt64,
                                                                      xmax_dt64)


            ymin = min(ymin,np.min(data_dict["y"][ifirst:ilast+1]))
            ymax = max(ymax,np.max(data_dict["y"][ifirst:ilast+1]))

        # end ofr
        return (ymin,ymax)
    # end def
    def scale_limits_for_plot(self,ymin, ymax, delta):

        ypmax = math.ceil(ymax / delta) * delta
        ypmin = math.floor(ymin / delta) * delta

        if ypmax == ypmin:

            ypmax = ypmax + delta / 2;
            ypmin = ypmin - delta / 2;
        # end if
        return (ypmin,ypmax)
    # end def
    def callback_zoom(self,event_ax):
        x_min, x_max = event_ax.get_xlim()
        y_min, y_max = event_ax.get_ylim()

        self.zoom_dict["subplotindex"] = self.buffer_subplot_title_list.index(event_ax.get_title())
        self.zoom_dict["xmin"] = x_min
        self.zoom_dict["xmax"] = x_max
        self.zoom_dict["ymin"] = y_min
        self.zoom_dict["ymax"] = y_max
        return

    def run(self):

        if len(self.dict_input["plotfile"]) > 0:
            plt.savefig(self.dict_input["plotfile"])
        # end if

        if self.dict_input["show"]:
            plt.show()
        else:
            plt.close('all')
        # end if
        return
    # end def
# end class
class maplot_bar_class:
    """
        dict_input["plotfile"] = fullfilename for png/jpg/pdf
    dict_input["show"] = True/False (default, True) to show
    dict_input["widget"] = True/False (default, True) widget mit Zeitspannenupdate
    dict_input["plot"] = plot_dict["title"] = text
                         plot_dict["xlabel"]   = "xname""
                         plot_dict["ylabel"]   = "yname"
                         plot_dict["legend"] = "best", "upper left","upper center","upper right","center left","center","center right","lower left","lower center","lower right"
                         plot_dict["x"] = np.array([x1,x2, ...])
                         plot_dict["y"]   = np.array([val1,val2, ...])
                         plot_dict["color"]   = 'k', (default,'b', 'g', 'r', 'c', 'm', 'y', 'k', 'w', ...)
                         plot_dict["label"]    = 'barxy' (default)
                         plot_dict["xline"]    = value wie etwa mean-Wert
                         plot_dict["xline_color"]   = 'k', (default,'b', 'g', 'r', 'c', 'm', 'y', 'k', 'w', ...)
                         plot_dict["xline_linewidth"]    = 1 (default)
                         plot_dict["xline_linestyle"]    = '-' (default, '--', '-.', ':', '')
                         plot_dict["xline_label"]    = 'xline' (default)

    """
    def __init__(self, dict_input):
        """
        """
        self.status = hdef.OKAY
        self.errtext = ""

        # Check dictionary plot from input
        #---------------------------------
        self.dict_input = dict_input
        self.plot_dict = dict_input["plot"]

        if "color" not in self.plot_dict.keys():
            self.plot_dict["color"] = 'k'
        # end if
        if "label" not in self.plot_dict.keys():
            self.plot_dict["label"] = 'barxy'
        # end if

        plt.bar(self.plot_dict["x"],self.plot_dict["y"], color=self.plot_dict["color"], label=self.plot_dict["label"])

        if "xline_color" not in self.plot_dict.keys():
            self.plot_dict["xline_color"] = 'k'
        # end if
        if "xline_linewidth" not in self.plot_dict.keys():
            self.plot_dict["xline_linewidth"] = 1
        # end if
        if "xline_linestyle" not in self.plot_dict.keys():
            self.plot_dict["xline_linestyle"] = '-'
        # end if
        if "xline_label" not in self.plot_dict.keys():
            self.plot_dict["xline_label"] = 'xline'
        # end if

        if "xline" in self.plot_dict.keys():
            plt.axvline(self.plot_dict["xline"],
                        color=self.plot_dict["xline_color"],
                        linestyle=self.plot_dict["xline_linestyle"],
                        linewidth=self.plot_dict["xline_linewidth"],
                        label=self.plot_dict["xline_label"])
        # end if

        if "xlabel" in self.plot_dict.keys():
            plt.xlabel(self.plot_dict["xlabel"])
        if "ylabel" in self.plot_dict.keys():
            plt.ylabel(self.plot_dict["ylabel"])

        if "title" in self.plot_dict.keys():
            plt.title(self.plot_dict["title"])

        if "legend" in self.plot_dict.keys():
            plt.legend(loc=self.plot_dict["legend"])

        return
    # end def
    def run(self):

        if len(self.dict_input["plotfile"]) > 0:
            plt.savefig(self.dict_input["plotfile"])
        # end if

        if self.dict_input["show"]:
            plt.show()
        else:
            plt.close('all')
        # end if
        return
    # end def
# end class

###########################################################################
# testen mit main
###########################################################################
if __name__ == '__main__':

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



    obj = maplot_date_plot_class(dict_input)
    obj.run()

    exit(0)