import numpy as np
import os, sys

t_path, _ = os.path.split(__file__)
tools_path = t_path + "\\.."
if (tools_path not in sys.path):
  sys.path.append(tools_path)
# endif

import tools.hfkt_type as hfkt_type
import tools.hfkt_date_time as hfkt_date_time

from wp_abfrage import wp_fkt as wp_fkt


class NpBaseClass:
    def __init__(self,args,np_name_list,class_def) -> None:

        self.class_def = class_def

        if len(args) == 0:
            for name in np_name_list:
                self.__setattr__(name, None)
            # end for
        else:
            n = len(np_name_list)
            count = 0
            for i,val in enumerate(args):

                if i < n:
                    self.__setattr__(np_name_list[i], val)
                    count += 1
                # end if
            # end for
            if count != n:
                raise Exception(f"NpBaseClass init ging schief Anzahl args: {count} ist ungleich anzulegenden {n = }")
            # end if
        # end if
        return
    def to_dict(self):
        # class_vars = vars(self.class_def)  # get any "default" attrs defined at the class level
        inst_vars = vars(self)  # get any attrs defined on the instance (self)
        # all_vars = dict(class_vars)
        # all_vars.update(inst_vars)
        # filter out private attributes
        all_vars = {k: v for k, v in inst_vars.items() if k != "class_def"}
        public_vars = {k: v for k, v in all_vars.items() if not k.startswith('_')}
        return public_vars
    # end def
    def to_store_dict(self):
        ddict = self.to_dict()
        ddict_trans = {}
        for key, value in ddict.items():
            if key in self.np_name_list:
                ddict_trans[key] = [ddict[key].tolist(),ddict[key].shape]
            else:
                ddict_trans[key] = value
            # end if
        # end for
        return ddict_trans
    # end def
    def from_store_dict(self,ddict):

        count = 0
        for key, value in ddict.items():

            if (key == "np_name_list") or (key == "class_def"):
                pass
            elif key in self.np_name_list:

                if (key == "start_np_array") \
                        or (key == "end_np_array") \
                        or (key == "high_np_array") \
                        or (key == "low_np_array") \
                        or (key == "volume_np_array"):

                    liste = ddict[key][0]

                    if len(liste) != 0:
                        if isinstance(liste[0],str):
                            ddict[key][0] = [float(i) for i in liste]
                        # end if
                    # end if
                # end if


                np_array = np.array(ddict[key][0]).reshape(ddict[key][1])
                self.__setattr__(key, np_array)
                count += 1
            else:
                self.__setattr__(key, value)
            # end if
        # end for
        if count != len(self.np_name_list):
            raise Exception(f"NpBaseClass from_store_dict() ging schief Anzahl args: {count} ist ungleich anzulegenden n = {len(self.np_name_list)}")
        return
    # end def
    def from_np_array_list(self,np_array_list):

        count = 0
        for i, np_array in enumerate(np_array_list):

            if i < len(self.np_name_list):
                self.__setattr__(self.np_name_list[i], np_array)
                count += 1
            # end if
        # end for
        if count != len(self.np_name_list):
            raise Exception(f"NpBaseClass from_np_array_list() ging schief Anzahl args: {count} ist ungleich anzulegenden n = {len(self.np_name_list)}")
        return
    # end def
    def __str__(self):
        return f"NpBaseClass mit np_arrays: {self.np_name_list} und file_base_name = {self.file_base_name}  "
    # end def
# end class

class NpUsdEuroClass(NpBaseClass):
    np_name_list: list[str] = ["dat_np_array","indice_np_array"]
    # file_base_name: str = "usdeuro_values"
    def __init__(self,*args):
        super().__init__(args,np_name_list=self.np_name_list,class_def = NpUsdEuroClass)
        self.currency: str = ""
        self.filename: str = ""
        return
    # end def
    def get_last_data(self):
        if hasattr(self, 'dat_np_array'):
            if self.dat_np_array is not None:
                dat_act = self.dat_np_array[-1]
                array_act = self.indice_np_array[-1]
                return (dat_act,array_act)
            # end if
        # end if
        return (None,None)
    # end def
    def get_first_data(self):
        if hasattr(self, 'dat_np_array'):
            if self.dat_np_array is not None:
                dat_0 = self.dat_np_array[0]
                array_0 = self.indice_np_array[0]
                return (dat_0,array_0)
            # end if
        # end if
        return (None,None)
    def add_filename(self,filename):
        self.filename = filename
    # end def
    def set_currency(self,currency):
        self.currency = currency
    # end def
    def sort_by_dat(self):
        if hasattr(self, 'dat_np_array'):
            index_arr = np.argsort(self.dat_np_array)
            self.dat_np_array = np.array(self.dat_np_array)[index_arr]
            try:
                self.indice_np_array = np.array(self.indice_np_array)[index_arr]
            except:
                a = 0
            # end try
        # end if
    def reduce_end_dat(self,end_dat):

        if hasattr(self, 'dat_np_array'):

            if len(self.dat_np_array) > 0:

                self.sort_by_dat()

                edayend = hfkt_date_time.secs_to_end_of_day(end_dat)

                while self.dat_np_array[-1] > edayend:
                    self.dat_np_array    = np.delete(self.dat_np_array, -1)
                    self.indice_np_array  = np.delete(self.indice_np_array, -1)
                    if len(self.dat_np_array) == 0:
                        break
                # end while
            # end if
        # end if
    # end def


    # end def
class NpPriceVolumeClass(NpBaseClass):
    np_name_list: list[str] = ["dat_np_array","start_np_array","high_np_array","low_np_array","end_np_array","volume_np_array"]
    # file_base_name: str = ""
    def __init__(self,*args):
        super().__init__(args,np_name_list=self.np_name_list,class_def = NpPriceVolumeClass)
        self.currency: str = ""
        self.filename: str = ""
        return
    # end def
    def add_filename(self,filename):
        self.filename = filename
    def is_empty(self):
        if hasattr(self, 'dat_np_array'):
            if self.dat_np_array is None:
                return True
            elif len(self.dat_np_array) == 0:
                return True
            # end if
        # end if
        return False
    # end def
    def get_first_last_dat(self,formatstr):
        """
            (first_dat_str, last_dat_str) = self.get_first_last_dat(formatstr)
        """
        first_dat_str = ""
        last_dat_str  = ""
        if hasattr(self, 'dat_np_array'):
            if isinstance(self.dat_np_array, np.ndarray) and len(self.dat_np_array) > 0:
                first_dat = self.dat_np_array[0]
                last_dat = self.dat_np_array[-1]

                first_dat_str = hfkt_type.type_transform_direct(first_dat,"dat",formatstr)
                last_dat_str = hfkt_type.type_transform_direct(last_dat,"dat",formatstr)
        # end if
        return (first_dat_str,last_dat_str)
    # end def
    def sort_by_dat(self):

        if hasattr(self, 'dat_np_array'):
            index_arr = np.argsort(self.dat_np_array)
            self.dat_np_array    = np.array(self.dat_np_array)[index_arr]
            try:
                self.start_np_array  = np.array(self.start_np_array)[index_arr]
            except:
                raise Exception(f"start_np_array kann nicht sortiert werden")
            # end try
            self.high_np_array   = np.array(self.high_np_array)[index_arr]
            self.low_np_array    = np.array(self.low_np_array)[index_arr]
            self.end_np_array    = np.array(self.end_np_array)[index_arr]
            self.volume_np_array = np.array(self.volume_np_array)[index_arr]
        # end if
    # end def
    def reduce_end_dat(self,end_dat):

        if hasattr(self, 'dat_np_array'):

            if len(self.dat_np_array) > 0:

                self.sort_by_dat()

                edayend = hfkt_date_time.secs_to_end_of_day(end_dat)

                while self.dat_np_array[-1] > edayend:
                    self.dat_np_array    = np.delete(self.dat_np_array, -1)
                    self.start_np_array  = np.delete(self.start_np_array, -1)
                    self.high_np_array   = np.delete(self.high_np_array, -1)
                    self.low_np_array    = np.delete(self.low_np_array, -1)
                    self.end_np_array    = np.delete(self.end_np_array, -1)
                    self.volume_np_array = np.delete(self.volume_np_array, -1)
                    if len(self.dat_np_array) == 0:
                        break
                # end while
            # end if
        # end if
    # end def
    def delete_nan_items(self):
        index_list = []
        if hasattr(self, 'dat_np_array') and (len(self.dat_np_array) > 0):

            for i,val in enumerate(self.dat_np_array):

                try:
                    if np.isnan(val):
                        index_list.append(i)
                    elif np.isnan(self.start_np_array[i]):
                        index_list.append(i)
                    elif np.isnan(self.high_np_array[i]):
                        index_list.append(i)
                    elif np.isnan(self.low_np_array[i]):
                        index_list.append(i)
                    elif np.isnan(self.end_np_array[i]):
                        index_list.append(i)
                    elif np.isnan(self.volume_np_array[i]):
                        index_list.append(i)
                    # end if
                except:
                    a = 0

            # end for

            for i in reversed(index_list):
                self.dat_np_array = np.delete(self.dat_np_array, i)
                self.start_np_array = np.delete(self.start_np_array, i)
                self.high_np_array = np.delete(self.high_np_array, i)
                self.low_np_array = np.delete(self.low_np_array, i)
                self.end_np_array = np.delete(self.end_np_array, i)
                self.volume_np_array = np.delete(self.volume_np_array, i)
                if len(self.dat_np_array) == 0:
                    break
                # end if
            # end for
        # end if

        return index_list
    # end def
    def interpolate_nan_items(self):
        """
        type = self.interpolate_nan_items()
        type = 0 no manipulation
        type = 1 intepolation
        type = 2 Daten am Ende wegnehmen
        """
        type = 0
        if hasattr(self, 'dat_np_array') and (len(self.dat_np_array) > 0):

            n = len(self.dat_np_array)


            index_pair_list = []
            for i in range(n):

                for j,name in enumerate(self.np_name_list):

                    np_array = getattr(self,name)
                    if np.isnan(np_array[i]):
                        index_pair_list.append((i, j))
                # end for
            # end for
            for i,j in reversed(index_pair_list):


                if (i == 0) and (n>1): # Wert von i=1 nehmen
                    type = 1
                    if j == 0: # date
                        self.dat_np_array[i] = wp_fkt.naechster_handelstag_timestamp(self.dat_np_array[i+1], vorwaerts=False)
                    else:
                        np_array = getattr(self, self.np_name_list[j])
                        np_array[i] = np_array[i+1]
                        setattr(self,self.np_name_list[j],np_array)
                    # end if

                elif (i == n-1): # letzen Wert weglöschen

                    type = 2
                    self.dat_np_array = np.delete(self.dat_np_array, i)
                    self.start_np_array = np.delete(self.start_np_array, i)
                    self.high_np_array = np.delete(self.high_np_array, i)
                    self.low_np_array = np.delete(self.low_np_array, i)
                    self.end_np_array = np.delete(self.end_np_array, i)
                    self.volume_np_array = np.delete(self.volume_np_array, i)
                    if len(self.dat_np_array) == 0:
                        break
                    # end if
                else: # ansonsten interpolieren
                    type = 1
                    if j == 0: # date
                        self.dat_np_array[i] = wp_fkt.naechster_handelstag_timestamp(self.dat_np_array[i - 1],
                                                                                    vorwaerts=True)
                    else:
                        np_array = getattr(self, self.np_name_list[j])
                        np_array[i] = (np_array[i+1]+np_array[i-1])/2.
                        setattr(self, self.np_name_list[j], np_array)
                    # end if
                # end if
            # end for
        # end if
        return type
    # end def
    def interpolate_Ausreisser(self):
        """
        flag = self.interpolate_Ausreisser()
        """
        factor_std = 8
        flag = False
        if hasattr(self, 'dat_np_array') and (len(self.dat_np_array) > 0):

            n = len(self.dat_np_array)

            value_pair_list = []
            name_list = self.np_name_list[1:5]
            for j, name in enumerate(name_list):
                np_array = getattr(self, name_list[j])
                mean = np.mean(np_array)
                std = np.std(np_array)
                value_pair_list.append((mean,std*factor_std))
            # end for

            index_pair_list = []
            for i in range(n):

                for j,name in enumerate(name_list):

                    np_array = getattr(self,name)
                    if abs(np_array[i]-value_pair_list[j][0]) > value_pair_list[j][1]:
                        index_pair_list.append((i, j))
                # end for
            # end for
            for i,j in reversed(index_pair_list):

                flag = True
                if (i == 0) and (n>1): # Wert von i=1 nehmen

                    np_array = getattr(self, name_list[j])
                    dat_str_P = hfkt_type.type_transform_direct(self.dat_np_array[0],"dat","datStrP")
                    print(f"interpolate_Ausreisser ({dat_str_P}): np_ob.{name_list[j]}[0] = {np_array[0]} => {np_array[1]} gesetzt")
                    np_array[i] = np_array[i + 1]
                    setattr(self, name_list[j], np_array)


                    # if j == 0: # date
                    #     self.dat_np_array[i] = wp_fkt.naechster_handelstag_timestamp(self.dat_np_array[i + 1],
                    #                                                                 vorwaerts=False)
                    # else:
                    #
                    #     np_array = getattr(self, name_list[j])
                    #     np_array[i] = np_array[i+1]
                    #     setattr(self,name_list[j],np_array)
                    # # end if
                elif i > n-1:
                    pass  # wurde schon am Ende gelöscht
                elif (i == n-1): # letzen Wert weglöschen

                    np_array = getattr(self, name_list[j])
                    dat_str_P = hfkt_type.type_transform_direct(self.dat_np_array[i], "dat", "datStrP")
                    print(f"interpolate_Ausreisser ({dat_str_P}): np_ob.{name_list[j]}[{i}] = {np_array[i]} am Ende löschen")

                    self.dat_np_array = np.delete(self.dat_np_array, i)
                    self.start_np_array = np.delete(self.start_np_array, i)
                    self.high_np_array = np.delete(self.high_np_array, i)
                    self.low_np_array = np.delete(self.low_np_array, i)
                    self.end_np_array = np.delete(self.end_np_array, i)
                    self.volume_np_array = np.delete(self.volume_np_array, i)
                    n -= 1
                    if len(self.dat_np_array) == 0:
                        break
                    # end if
                else: # ansonsten interpolieren

                    fac = self.get_neighbour_factor(i, name_list[j], n, index_pair_list)

                    np_array = getattr(self, name_list[j])
                    dat_str_P = hfkt_type.type_transform_direct(self.dat_np_array[i], "dat", "datStrP")
                    print(f"interpolate_Ausreisser ({dat_str_P}): np_ob.{name_list[j]}[{i}] = {np_array[i]} => {(np_array[i - 1] + np_array[i + 1]) / 2. * fac}")

                    np_array[i] = (np_array[i - 1] + np_array[i + 1]) / 2. * fac
                    setattr(self, name_list[j], np_array)

                    # if j == 0: # date
                    #     self.dat_np_array[i] = wp_fkt.naechster_handelstag_timestamp(self.dat_np_array[i - 1],
                    #                                                                 vorwaerts=True)
                    # else:
                    #     fac = self.get_neighbour_factor(i, j, n, index_pair_list)
                    #
                    #     np_array = getattr(self, name_list[j])
                    #     np_array[i] = (np_array[i - 1] + np_array[i + 1]) / 2. * fac
                    #     setattr(self, name_list[j], np_array)
                    # # end if
                # end if
            # end for
        # end if
        return flag
    # end def
    def get_neighbour_factor(self,i,name,n,index_pair_list):
        """
            fac = self.get_neighbour_factor(i, j, n,index_pair_list)
        """

        if (i == 0) or (i == n-1) or (name == self.np_name_list[5]) or (name == self.np_name_list[0]): # Wenn erste Zeile oder letzte Zeile in Datensatz oder wenn Volumen (hat keine Nachbar)
            fac = 1.0
        else:

            # neighbour
            neighbour_list = [na for na in [self.np_name_list[1],self.np_name_list[2],self.np_name_list[3],self.np_name_list[4]] if na != name]

            neighb= None
            for neighbour in neighbour_list:
                if (i,neighbour) not in index_pair_list:
                    neighb = neighbour
                    break
                # end if
            # end for

            if neighb is None:
                fac = 1.0
            else:
                np_array = getattr(self, neighb)
                if i >= len(np_array):
                    i = len(np_array)-2

                fac = np_array[i] / ((np_array[i+1]+np_array[i-1])/2.)
            # end if
        # end if
        return fac
    # end def
    def set_currency(self,currency):

        if currency.find("€") >= 0:
            self.currency = "euro"
        elif currency.lower().find("euro") >= 0:
            self.currency = "euro"
        elif currency.find("$") >= 0:
            self.currency = "dollar"
        elif currency.lower().find("dollar") >= 0:
            self.currency = "dollar"
        elif currency.lower().find("chf") >= 0:
            self.currency = "chf"
        elif currency.lower().find("gbp") >= 0:
            self.currency = "gbp"
        elif currency.lower().find("£") >= 0:
            self.currency = "gbp"
        elif currency.find("%") >= 0:
            self.currency = "percent"
        elif currency.lower().find("percent") >= 0:
            self.currency = "percent"
        else:
            raise Exception(f"currency nicht gefundent werden")
        # end if
        return
    # end def
    def get_currency(self):
        return self.currency
    # end def
    def is_currency(self, currency):
        if (currency.find("€") >= 0) or (currency.lower().find("euro") >= 0):
            if self.currency == "euro":
                return True
            else:
                return False
            # end if
        elif (currency.find("$") >= 0) or (currency.lower().find("dollar") >= 0) or (currency.lower().find("usd") >= 0):
            if self.currency == "dollar":
                return True
            else:
                return False
            # end if
        elif (currency.lower().find("chf") >= 0):
            if self.currency == "chf":
                return True
            else:
                return False
            # end if
        elif (currency.lower().find("gbp") >= 0) or (currency.lower().find("£") >= 0):
            if self.currency == "gbp":
                return True
            else:
                return False
            # end if
        elif (currency.find("%") >= 0) or (currency.lower().find("percent") >= 0):
            if self.currency == "percent":
                return True
            else:
                return False
            # end if
        else:
            raise Exception(f"currency nicht gefundent werden")
        # end if
        return


    # end def
###############################################################################
if __name__ == '__main__':

    np_dat_array = np.array([0,1,2,3,4,5,6])
    np_ue_array = np.array([1.2,1.3,1.25,1.5,1.4,1.3,1.6])
    obj = NpUsdEuroClass(np_dat_array,np_ue_array)

    ddict_trans = obj.to_store_dict()
    print(ddict_trans)

    obj1 = NpUsdEuroClass()
    obj1.from_store_dict(ddict_trans)

    print(obj1.dat_np_array)
    print(obj1.indice_np_array)
