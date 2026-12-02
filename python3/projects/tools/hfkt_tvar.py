"""
Build dataclasses:

class TVal(name,val,type,unit)
class TList(names,vals,types,units):
class TTable(names,table,types,units):

Build value for TVal:

obj = hfkt_tvar.build_val(name,val,type)                        build single variable as TVal
obj = hfkt_tvar.build_val(name,val,type,type_store)             build single variable as TVal with type to store
obj = hfkt_tvar.build_list(names,vals,types)                    build list variable as TList
obj = hfkt_tvar.build_list(names,vals,types,types_store)        build list variable as TList with type-list to store
obj = hfkt_tvar.build_default_list(names,types)
obj = hfkt_tvar.build_empty_table(names,types)                  build table (llist) variable as TTable but empty
obj = hfkt_tvar.build_table(names,table,types)                  build table (llist) variable as TTable
obj = hfkt_tvar.build_table(names,table,types,types_store)      build table (llist) variable as TTable with type-list to store
obj = hfkt_tvar.build_table_from_list(tlist,types_store)
obj = hfkt_tvar.build_table_from_list(tlist)

(status,errtext) = proof_val(name,val,type)                     proof values to build TVal, TList, TTable
(status,errtext) = proof_list(names,vals,types)
(status,errtext) = proof_table(names,table,types)

type  = get_type(tval)                                         get type of single value
val   = get_val(tval,type)                                     get single value out of TVal with given type
vals  =  get_list(tlist, types)                                get list values out of TList with given types
val   =  get_val_from_list(tlist,name,type)                    get one value from tlist with given name and type
val   =  get_val_from_list(tlist,name)                         get one value from tlist with given name
val   =  get_val_from_list(tlist,index)                        get one value from tlist with given index
index =  get_index_from_list(tlist,name)
index =  get_index_from_table(ttable,name)
flag  =  check_name_from_list(tlist,name)                      True/False
flag  =  check_name_from_table(ttable,name)                    True/False
table =  get_table(ttable, types)                              get table values out of TTable with given types
tlist =  get_list_from_table(ttable,irow)
liste =  get_col_list_from_table(ttable,icol)
liste =  get_col_list_from_table(ttable,name)
liste =  get_col_list_from_table(ttable,icol,type)
liste =  get_col_list_from_table(ttable,name,type)
val   =  get_val_from_table(ttable,irow,name,type)
val   =  get_val_from_table(ttable,irow,name)
val   =  get_val_from_table(ttable,irow,index,type)
val   =  get_val_from_table(ttable,irow,index)
type  =  get_type_from_table(ttable,name)
type  =  get_type_from_table(ttable,indx)
names =  get_names(ttable)
names =  get_names(tlist)
vals  =  get_vals(ttable)
vals  =  get_vals(tlist)
types =  get_types(ttable)
types =  get_types(tlist)
(val_dict_list,type_dict) = get_dict_list_from_table(ttable)
(val_dict,type_dict) = get_dict_list_from_list(ttable)
ttable = add_list_to_table(ttable,tlist)
ttable = insert_list_to_table(ttable,tlist,irow)
ttable = add_data_set_to_table(ttable,data_list)
ttable = add_row_liste_to_table(ttable, name,add_row_liste,type)
ttable = set_val_in_table(ttable,val,irow,name,type)
ttable = set_val_in_table(ttable,val,irow,name)
ttable = set_val_in_table(ttable,val,irow,icol,type)
ttable = set_val_in_table(ttable,val,irow,icol)

tlist  = set_val_in_list(tlist,val,name,type)
tlist  = set_val_in_list(tlist,val,name)
tlist  = set_val_in_list(tlist,val,icol,type)
tlist  = set_val_in_list(tlist,val,icol)
ttable = erase_irows_in_table(ttable,irow_erase_list)
ttable = erase_irows_in_table(ttable,irow)
ttable = sort_col_in_table(ttable,name,aufsteigend=1)
ttable = sort_col_in_table(ttable,name)
ttable = sort_col_in_table(ttable,index,aufsteigend=1)
ttable = sort_col_in_table(ttable,index)
tlist  = transform_icol_list(tlist,new_name_list)
tlist  = transform_type_list(tlist,new_type_list)
ttable = transform_icol_table(ttable,new_name_list)
ttable = transform_type_table(ttable,new_type_list)
flag   = is_table(ttable)
flag   = is_list(tlist)
index  = find_value_in_list_list(tlist,val)                    index = None if not found
index  = find_value_in_list_list(tlist,val,type)
ttable = add_table_to_table(table,tableadd)
status = write_table_to_csv(ttable,filename)
status = write_table_to_excel(ttable,filename)
flag   = table_has_units(ttable)

"""
import os, sys
from dataclasses import dataclass, field
import copy

tools_path = os.getcwd() + "\\.."
if (tools_path not in sys.path):
    sys.path.append(tools_path)
# # endif

# Hilfsfunktionen
import tools.hfkt_def as hdef
import tools.hfkt_type as htype
import tools.hfkt_list as hlist
import tools.hfkt_io as hio





# @dataclass
# class TVal:
#     name: str                # name
#     unit: str                # eine Einheit
#     val: str | int | float   # any value
#     type: str                # type siehe hfk_type.type_proof()

class TVal:
    def __init__(self,name: str,val: str | int | float,type: str,unit=""):
        self.name = copy.copy(name)
        self.unit = copy.copy(unit)
        self.val = copy.copy(val)
        self.type = copy.copy(type)

# @dataclass
# class TList:
#     names: list[str]         # list of names
#     units: list[str]         # list of units
#     comments: list[str]      # list of comments
#     vals: list               # list of values
#     types: list[str]         # list of types
#     n: int = field(init=False)               # length of list
#
#     def __post_init__(self):
#         self.n = len(self.names)

class TList:
    def __init__(self,names: list[str],vals: list,types: list[str],units: list[str]=None,comments:list[str]=None):
        self.names = copy.copy(names)
        if units is None:
            self.units = ["" for name in self.names]
        else:
            self.units = copy.copy(units)
        # end if
        if comments is None:
            self.comments = ["" for name in self.names]
        else:
            self.comments = copy.copy(comments)
        # end if
        self.vals = copy.copy(vals)
        self.types = copy.copy(types)
        self.n = len(self.names)

# @dataclass
# class TTable:
#     names: list[str]         # list of names
#     units: list[str]         # list of units
#     table: list[list]        # list of list of values (table)
#     types: list[str]         # list of types
#     n: int = field(init=False)              # length of names
#     ntable: int = field(init=False)          # length of table
#
#     def __post_init__(self):
#         self.ntable = len(self.table)
#         self.n      = len(self.names)

class TTable:
    def __init__(self,names: list[str],table: list[list],types: list[str],units: list[str]=None):
        self.names = copy.copy(names)
        if units is None:
            self.units = ["" for name in self.names]
        else:
            self.units = copy.copy(units)
        # end if
        self.table = copy.deepcopy(table)
        self.types = copy.copy(types)
        self.ntable = len(self.table)
        self.n = len(self.names)
    # end def
# end class

def build_val(name: str,val: any,type: str,type_store: str=None):
    '''
    
    :param name:
    :param val:
    :param type:
    :param type_store:
    :return: obj = hfkt_tvar.build_val(name,val,type)
             obj = hfkt_tvar.build_val(name,val,type,type_store)
    '''
    
    if type_store is None: # proof
        # proof value
        # if type == "yearStr":
        #     a = 0
        # end if
        (okay,wert) = htype.type_proof(val,type)
        if okay != hdef.OKAY:
            raise Exception(f"Error build_val: type_proof for val={val} not possible type = {type}")
        else:
            return TVal(name=name,val=wert,type=type)
        # end if
    else: # transform
        # transform value
        (okay,wert) = htype.type_transform(val,type,type_store)
        if okay != hdef.OKAY:
            raise Exception(f"Error build_val: type_transform for val={val} not possible from type = {type} tp type_store={type_store}")
        else:
            return TVal(name=name,val=wert,type=type_store)
        # end if
    # end if
# end def
def build_list(names: list, vals: list, types: list, types_store: list=None, units: list=None):
    '''
    
    :param names:
    :param vals:
    :param types:
    :param types_store:
    :return: obj = hfkt_tvar.build_list(names,vals,types)
             obj = hfkt_tvar.build_list(names,vals,types,types_store)
    '''
    
    n = min(len(names),len(vals))
    n = min(n,len(types))
    if types_store is not None:
        n = min(n,len(types_store))
    # end if
    nnames = [None for i in range(n)]
    vvals =  [None for i in range(n)]
    ttypes =  [None for i in range(n)]
    uunits =  [None for i in range(n)]

    if types_store is None: # proof
        
        for i in range(n):
            
            nnames[i] = names[i]
            
            # proof value
            (okay, wert) = htype.type_proof(vals[i], types[i])
            if okay != hdef.OKAY:
                raise Exception(f"Error build_list: type_proof for vals[{i}]={vals[i]} not possible types[{i}] = {types[i]}")
            else:
                vvals[i] = wert
                ttypes[i] = types[i]
                if units is not None:
                    uunits[i] = units[i]
            # end if
        # rnf for
        
    else:  # transform
        for i in range(n):
            
            nnames[i] = names[i]
            
            # transform value
            (okay, wert) = htype.type_transform(vals[i], types[i], types_store[i])
            if okay != hdef.OKAY:
                raise Exception(
                    f"Error build_val: type_transform for vals[{i}]={vals[i]} not possible from types[{i}] = {types[i]} tp types_store[{i}]={types_store}")
            else:
                vvals[i] = wert
                ttypes[i] = types_store[i]
                if units is not None:
                    uunits[i] = units[i]

            # end if
    # end if
    return TList(names=nnames,vals=vvals,types=ttypes,units=uunits)
# end def
def build_default_list(names: list,types: list):
    '''
    
    :param names:
    :param types:
    :return:
    '''
    n = min(len(names),len(types))
    
    nnames = names[0:n]
    ttypes = types[0:n]
    vvals = []
    for i in range(n):
        wert = htype.type_get_default(ttypes[i])
        vvals.append(wert)
    # end if
    return build_list(nnames, vvals, ttypes)
# end def
def build_empty_table(names: list, types:list, types_store:list=None):
    """
    build table (llist) variable as TTable but empty
    :return: obj = hfkt_tvar.build_empty_table(names,table,types)
             obj = hfkt_tvar.build_empty_table(names,table,types,types_store)
    """

    return build_table(names,[], types, types_store,units=None)
# end def
def build_table(names: list, table: list, types:list, types_store:list=None,units=None):
    '''
    
    :param names:
    :param table:
    :param types:
    :param types_store:
    :return: obj = hfkt_tvar.build_table(names,table,types)
             obj = hfkt_tvar.build_table(names,table,types,types_store)
             obj = hfkt_tvar.build_table(names,table,types,types_store,units)
    '''
    
    ntable = len(table)
    if ntable == 0:
        if types_store is None:
            return TTable(names=names, table=[], types=types, units=units)
        else:
            return TTable(names=names, table=[], types=types_store, units=units)
        raise Exception(
            f"Error build_table: table is empty")
    # end if
    
    n = min(len(names), len(table[0]))
    n = min(n, len(types))
    if types_store is not None:
        n = min(n, len(types_store))
    # end if
    nnames = [None for i in range(n)]
    ttable = []
    ttypes = [None for i in range(n)]
    uunits = [None for i in range(n)]
    if types_store is None:  # proof
        
        # first row of table:
        vvals = [None for i in range(n)]
        for i in range(n):
            
            nnames[i] = names[i]
            
            # proof value
            (okay, wert) = htype.type_proof(table[0][i], types[i])
            if okay != hdef.OKAY:
                raise Exception(
                    f"Error build_table: type_proof for table[0][{i}]= \"{table[0][i]}\" not possible types[{i}] = {types[i]}")
            else:
                vvals[i] = wert
                ttypes[i] = types[i]
                if units is not None:
                    uunits[i] = units[i]
            # end if
        # end for
        ttable.append(vvals)
        
        # all following rows of table:
        for index in range(1,ntable):
            vvals = [None for i in range(n)]
            for i in range(n):
                
                # proof value
                (okay, wert) = htype.type_proof(table[index][i], types[i])
                if okay != hdef.OKAY:
                    raise Exception(
                        f"Error build_table: type_proof for table[{index}][{i}]={table[index][i]} not possible types[{i}] = {types[i]}")
                else:
                    vvals[i] = wert
                # end if
            # end for
            ttable.append(vvals)
        # end for
    else:  # transform
        # first row of table:
        vvals = [None for i in range(n)]
        for i in range(n):
            
            nnames[i] = names[i]
            
            # transform value
            (okay, wert) = htype.type_transform(table[0][i], types[i], types_store[i])
            if okay != hdef.OKAY:
                raise Exception(
                    f"Error build_table: type_transform for table[0][{i}]={table[0][i]} not possible from types[{i}] = {types[i]} tp types_store[{i}]={types_store[i]}")
            else:
                vvals[i] = wert
                ttypes[i] = types_store[i]
                if units is not None:
                    uunits[i] = units[i]
            # end if
        # end ofr
        ttable.append(vvals)
        # all following rows of table:
        for index in range(1, ntable):
            vvals = [None for i in range(n)]
            for i in range(n):
                # transform value
                (okay, wert) = htype.type_transform(table[index][i], types[i], types_store[i])
                if okay != hdef.OKAY:
                    raise Exception(
                        f"Error build_val: type_transform for table[{index}][{i}]={table[index][i]} not possible from types[{i}] = {types[i]} tp types_store[{i}]={types_store[i]}")
                else:
                    vvals[i] = wert
                    ttypes[i] = types_store[i]
                # end if
            # end ofr
            ttable.append(vvals)
        # end for
    # end if
    return TTable(names=nnames, table=ttable, types=ttypes, units=uunits)
# end def
def build_table_from_list(tlist,types_store= None):
    '''
    
    :param tlist:
    :param types_store:
    :return: obj = hfkt_tvar.build_table_from_list(tlist,types_store)
             obj = hfkt_tvar.build_table_from_list(tlist)
    '''
    
    return build_table(tlist.names, [tlist.vals], tlist.types, types_store)
def build_table_default_value(names,default_liste,ntable,types):
    '''
    
    :param header_liste:
    :param default_index_liste:
    :param ntable:
    :param type_index_liste:
    :return:
    '''
    
    if isinstance(default_liste,list):
        val_liste = default_liste
    else:
        n = min(len(names), len(types))
        val_liste = [default_liste for i in range(n)]
    # end if
    table = [val_liste for i in range(ntable)]
    
    return build_table(names, table, types)
    
def proof_val(name:str,val:any,type: str):
    '''
    
    :param name:
    :param val:
    :param type:
    :return: (status,errtext) = proof_val(name,val,type)
    '''
    status = hdef.OKAY
    errtext = ""
    
    # proof value
    (status, wert) = htype.type_proof(val, type)
    
    if status != hdef.OKAY:
        errtext = f"hfkt_tvar.proof_val val = {val} is not in type = {type} for variable = {name}"
    # end if
    
    return (status, errtext)
# end def
def proof_list(names:list, vals:list, types:list):
    '''

    :param names:
    :param vals:
    :param types:
    :return: (status,errtext) = proof_list(names,vals,types)
    '''
    status = hdef.OKAY
    errtext = ""
    
    for i in range(len(names)):
        
        # proof value
        (status, wert) = htype.type_proof(vals[i], types[i])
        if status != hdef.OKAY:
            errtext = f"hfkt_tvar.proof_list val[{i}] = {vals[i]} is not in types[{i}] = {types[i]} for names[{i}] = {names[i]}"
            return (status, errtext)
        # end if
    # rnf for
    
    return (status, errtext)
# end def
def proof_table(names:list, table:list, types:list):
    '''

    :param names:
    :param table:
    :param types:
    :return: (status,errtext) = proof_table(names,table,types)
    '''
    status = hdef.OKAY
    errtext = ""
    
    # all following rows of table:
    for index in range(len(table)):
        vals = table[index]
        for i in range(len(vals)):
            
            # proof value
            (status, wert) = htype.type_proof(table[index][i], types[i])
            if status != hdef.OKAY:
                errtext = f"hfkt_tvar.proof_table table[{index}][{i}]={table[index][i]} is not in types[{i}] = {types[i]} for names[{i}] = {names[i]}"
                return (status, errtext)
            # end if
        # end for
    # end for
    
    return (status, errtext)
# end def
def get_type(tval:TVal):
    '''
    
    :param tval:
    :return: type  = get_type(tval)
    '''
    return tval.type
# end def
def get_val(tval:TVal,type: str = None):
    '''
    
    :param tval:
    :param type:
    :return: val = get_val(tval,type)
             val = get_val(tval)
    '''
    # transform value
    if type is None:
        wert = tval.val
    else:
    
        (okay, wert) = htype.type_transform(tval.val, tval.type, type)
    
        if okay != hdef.OKAY:
            raise Exception(
                f"Error get_val: type_transform for tval.val ={tval.val} not possible from tval.type = {tval.type} to type={type} for variable = {tval.name}")
        # end if
    
    return wert
# end def
def get_list(tlist: TList, types: list):
    '''
    
    :param tlist:
    :param types:
    :return: vals =  get_list(tlist, types)
    '''
    vals = []
    
    for i in range(tlist.n):
        
        (status,wert) = htype.type_transform(tlist.vals[i], tlist.types[i], types[i])
        if status != hdef.OKAY:
            raise Exception(
                f"Error get_list: type_transform for tlist.vals[{i}] ={tlist.vals[i]} not possible from type tlist.types[{i}] = {tlist.types[i]} to types[{i}]={types[i]} for names[{i}] = {tlist.names[i]}")
        # end if
        vals.append(wert)
    # end for
    
    return  vals
# end def
def get_val_from_list(tlist,name,type=None):
    '''
    get one value from tlist with given name and type
    :param tlist:
    :param name:
    :param type:
    :return: val   =  get_val_from_list(tlist,name,type)
             val   =  get_val_from_list(tlist,name)
             val   =  get_val_from_list(tlist,index,type)
             val   =  get_val_from_list(tlist,index)
    '''


    if isinstance(name,int):
        if len(tlist.vals) == 0:
            raise Exception(
                f"Error get_val_from_list: tlist = {tlist} is leer")
        # end if
        index = name
        if index >= len(tlist.names):
            index  = len(tlist.names)-1
        # end if
    else:
        index = get_index_from_list(tlist, name)
    # end if
    
    if type is not None:
    
        (status, wert) = htype.type_transform(tlist.vals[index], tlist.types[index], type)
    
        if status != hdef.OKAY:
            raise Exception(
                f"Error get_val_from_list: type_transform for tlist.vals[{index}] = {tlist.vals[index]} not possible from tlist.types[{index}] = {tlist.types[index]} to type={type} for variable = {tlist.names[index]}")
        # end if
    else:
        wert = tlist.vals[index]
    # end if
    return wert
# end def
def get_index_from_list(tlist, name):
    '''
    get index from tlist with given name
    :param tlist:
    :param name:
    :param type:
    :return: index   =  get_index_from_list(tlist,name)
    '''
    
    index_list = hlist.search_value_in_list_return_indexlist(tlist.names, name)
    if len(index_list) == 0:
        raise Exception(
            f"Error get_val_from_list: tlist.namess = {tlist.names} hat nicht den gesuchten namen:{name = }")
    else:
        index = index_list[0]
    # end if
    
    return index


# end def
def get_index_from_table(ttable, name):
    '''
    get index from ttable with given name
    :param tlist:
    :param name:
    :param type:
    :return: index   =  get_index_from_table(ttable,name)
    '''
    
    index_list = hlist.search_value_in_list_return_indexlist(ttable.names, name)
    if len(index_list) == 0:
        raise Exception(
            f"Error get_val_from_list: tlist.namess = {ttable.names} hat nicht den gesuchten namen:{name = }")
    else:
        index = index_list[0]
    # end if
    
    return index


# end def
def check_name_from_list(tlist,name):
    '''
    
    :param tlist:
    :param name:
    :return: flag  =  check_name_from_list(tlist,name)
    '''
    index_list = hlist.search_value_in_list_return_indexlist(tlist.names, name)
    if len(index_list) == 0:
        return False
    
    return True
# end def
def check_name_from_table(ttable,name):
    '''
    
    :param tlist:
    :param name:
    :return: flag  =  check_name_from_table(ttable,name)
    '''
    return check_name_from_list(ttable,name)
# end def



def get_table(ttable: TTable, types: list):
    '''

    :param tlist:
    :param types:
    :return: vals =  get_table(ttable, types)
    '''
    table = []
    for index in range(ttable.ntable):
    
        vals = []
    
        for i in range(ttable.n):
        
            (status, wert) = htype.type_transform(ttable.table[index][i], ttable.types[i], types[i])
            if status != hdef.OKAY:
                raise Exception(
                    f"Error get_list: type_transform for ttable.table[{index}][{i}] = {ttable.table[index][i]} not possible from type ttable.types[{i}] = {ttable.types[i]} to types[{i}]={types[i]} for names[{i}] = {ttable.names[i]}")
            # end if
            vals.append(wert)
        # end for

        table.append(vals)
    # end for
    return table
# end def
def get_list_from_table(ttable,irow):
    '''
    
    :param ttable:
    :param irow:
    :return: tlist =  get_list_from_table(ttable,irow)
    '''
 
    if irow >= ttable.ntable:
        irow = ttable.ntable-1
    elif irow < 0:
        irow = 0
    # end if
    
    tlist = build_list(ttable.names,ttable.table[irow], ttable.types)
    
    return tlist
# end def
def get_col_list_from_table( ttable,icol,type=None):
    """
        liste =  get_col_list_from_table(ttable,icol)
        liste =  get_col_list_from_table(ttable,name)
        liste =  get_col_list_from_table(ttable,icol,type)
        liste =  get_col_list_from_table(ttable,name,type)
    """
    if len(ttable.table) == 0:
        raise Exception(
            f"Error get_col_list_from_table: ttable = {ttable} is leer")
    # end if

    if isinstance(icol, str):
        icol = get_index_from_table(ttable, icol)
    elif icol >= len(ttable.names):
            icol = len(ttable.names)-1
    # end if

    if type is not None:
        liste = []
        for irow in range(ttable.ntable):

            (status, wert) = htype.type_transform(ttable.table[irow][icol], ttable.types[icol], type)

            if status != hdef.OKAY:
                raise Exception(
                    f"Error get_val_from_list: type_transform for ttable.table[{irow}][{icol}] = {ttable.table[irow][icol]} not possible from ttable.types[{icol}] = {ttable.types[icol]} to type={type} for variable = {ttable.names[col]}")
            # end if
            liste.append(wert)
        # end for
    else:
        liste  = [ttable.table[irow][icol] for irow in range(ttable.ntable)]
    # end if
    return liste
# end def

def get_val_from_table(ttable, irow,name, type=None):
    '''
    get one value from tlist with given name and type
    :param tlist:
    :param name:
    :param type:
    :return: val   =  get_val_from_table(ttable,irow,name,type)
             val   =  get_val_from_table(ttable,irow,name)
             val   =  get_val_from_table(ttable,irow,index,type)
             val   =  get_val_from_table(ttable,irow,index)
    '''
    
    if len(ttable.table) == 0:
        raise Exception(
            f"Error get_val_from_table: tlist = {ttable} is leer")
    # end if

    if irow >= ttable.ntable:
        irow = ttable.ntable-1
    elif irow < 0:
        irow = 0
    # end if
    
    if isinstance(name, int):
        index = name
        if index >= ttable.n:
            index = ttable.n - 1
        # end if
    else:
        index = get_index_from_table(ttable, name)
    # end if
    
    if type is not None:
        
        (status, wert) = htype.type_transform(ttable.table[irow][index], ttable.types[index], type)
        
        if status != hdef.OKAY:
            raise Exception(
                f"Error get_val_from_list: type_transform for ttable.table[{irow}][{index}] = {ttable.table[irow][index]} not possible from ttable.types[{index}] = {ttable.types[index]} to type={type} for variable = {ttable.names[index]}")
        # end if
    else:
        wert = ttable.table[irow][index]
    # end if
    return wert
# end def
def get_type_from_table(ttable,name):
    '''
    
    :param ttable:
    :param name:
    :return: type  =  get_type_from_table(ttable,name)
             type  =  get_type_from_table(ttable,index)
    '''
    if len(ttable.table) == 0:
        raise Exception(
            f"Error get_type_from_table: tlist = {ttable} is leer")
    # end if
    
    
    if isinstance(name, int):
        index = name
        if index >= ttable.n:
            index = ttable.n - 1
        # end if
    else:
        index = get_index_from_table(ttable, name)
    # end if
    return ttable.types[index]
# end def
def get_names(tvar:TTable|TList):
    '''

    :param tvar:
    :return: names =  get_names(ttable)
             names =  get_names(tlist)
    '''
    if is_list(tvar):
        return tvar.names
    elif is_table(tvar):
        return tvar.names
    else:
        raise Exception(f"Error get_names: tvar = {tvar} ist keine liste (TList) und keine table (TTable)")
    # end if
# end def
def get_vals(tvar:TTable|TList):
    '''

    :param tvar:
    :return: vals =  get_vals(ttable)
             vals =  get_vals(tlist)
    '''
    if is_list(tvar):
        return tvar.vals
    elif is_table(tvar):
        return tvar.table
    else:
        raise Exception(f"Error get_names: tvar = {tvar} ist keine liste (TList) und keine table (TTable)")
    # end if
# end def
def get_table(tvar:TTable|TList):
    '''

    :param tvar:
    :return: vals =  get_table(ttable)
    
    '''
    if is_list(tvar):
        return tvar.vals
    elif is_table(tvar):
        return tvar.table
    else:
        raise Exception(f"Error get_names: tvar = {tvar} ist keine liste (TList) und keine table (TTable)")
    # end if
# end def
def get_types(tvar:TTable|TList):
    '''

    :param tvar:
    :return: types =  get_types(ttable)
             types =  get_types(tlist)
    '''
    if is_list(tvar):
        return tvar.types
    elif is_table(tvar):
        return tvar.types
    else:
        raise Exception(f"Error get_names: tvar = {tvar} ist keine liste (TList) und keine table (TTable)")
    # end if
# end def
def get_dict_list_from_table(ttable):
    '''
    
    :param ttable:
    :return:  (val_dict_list,type_dict) = get_dict_list_from_table(ttable)
    '''
    val_dict_list = []
    type_dict ={}
    
    for irow in range(ttable.ntable):
        
        if irow == 0:
            for i in range(ttable.n):
                type_dict[ttable.names[i]] = ttable.types[i]
            # end for
        # end if
        
        val_dict = {}
        for i in range(ttable.n):
            val_dict[ttable.names[i]] = ttable.table[irow][i]
        # end for
        
        val_dict_list.append(val_dict)
    # end for
    
    return (val_dict_list,type_dict)
# end def
def get_dict_list_from_list(tlist):
    '''

    :param tlist:
    :return: (val_dict,type_dict) = get_dict_list_from_list(tlist)
    '''
    type_dict = {}
    val_dict = {}
    
    for i in tlist.n:
        val_dict[tlist.names[i]] = tlist.vals[i]
        type_dict[tlist.names[i]] = tlist.types[i]
    # end for
    
    return (val_dict, type_dict)
# ewnd def
def set_val_in_table(ttable,val,irow,name,type=None):
    '''
    
    :param ttable:
    :paran val
    :param irow:
    :param name:
    :param type:
    :return: ttable = set_val_in_table(ttable,val,irow,name,type)
             ttable = set_val_in_table(ttable,val,irow,name)
             ttable = set_val_in_table(ttable,val,irow,icol,type)
             ttable = set_val_in_table(ttable,val,irow,icol)
    '''
    
    # if len(ttable.table) == 0:
    #     raise Exception(
    #         f"Error set_val_in_table: tlist = {ttable} is leer")
    # # end if
    
    if irow >= ttable.ntable:
        irow = ttable.ntable
        tlist = build_default_list(ttable.names,ttable.types)
        ttable.table.append(tlist.vals)
        ttable.ntable += 1
    # end if
    
    if isinstance(name, int):
        index = name
        if index >= ttable.n:
            index = ttable.n - 1
        # end if
    else:
        index = get_index_from_table(ttable, name)
    # end if
    
    if type is not None:
        
        (status, wert) = htype.type_transform(val,type,ttable.types[index])
        
        if status != hdef.OKAY:
            raise Exception(
                f"Error set_val_in_table: type_transform for val = {val} not possible from type={type} to ttable.types[{index}] = {ttable.types[index]} for variable = {ttable.names[index]}")
        # end if
        ttable.table[irow][index] = wert
    else:
        (status, wert) = htype.type_proof(val,ttable.types[index])
        if status != hdef.OKAY:
            raise Exception(
                f"Error set_val_in_table: type_proof for val = {val} not possible from ttable.types[{index}] = {ttable.types[index]} for variable = {ttable.names[index]}")
        # end if
        ttable.table[irow][index] = wert
    # end if
    return ttable
# end def
def set_val_in_list(tlist, val, name, type=None):
    '''

    :param ttable:
    :paran val
    :param irow:
    :param name:
    :param type:
    :return:    tlist = set_val_in_list(tlist,val,name,type)
                tlist = set_val_in_list(tlist,val,name)
                tlist = set_val_in_list(tlist,val,icol,type)
                tlist = set_val_in_list(tlist,val,icol)
    '''
    
    if len(tlist.vals) == 0:
        raise Exception(
            f"Error set_val_in_table: tlist = {tlist} is leer")
    # end if
    
    if isinstance(name, int):
        index = name
        if index >= tlist.n:
            index = tlist.n - 1
        # end if
    else:
        index = get_index_from_list(tlist, name)
    # end if
    
    if type is not None:
        
        (status, wert) = htype.type_transform(val, type, tlist.types[index])
        
        if status != hdef.OKAY:
            raise Exception(
                f"Error set_val_in_table: type_transform for val = {val} not possible from type={type} to ttable.types[{index}] = {tlist.types[index]} for variable = {tlist.names[index]}")
        # end if
        tlist.vals[index] = wert
    else:
        (status, wert) = htype.type_proof(val, tlist.types[index])
        if status != hdef.OKAY:
            raise Exception(
                f"Error set_val_in_table: type_proof for val = {val} not possible from ttable.types[{index}] = {tlist.types[index]} for variable = {tlist.names[index]}")
        # end if
        tlist.vals[index] = wert
    # end if
    return tlist


# end def
def add_list_to_table(ttable: TTable,tlist: TList):
    '''
    
    :param ttable:
    :param tlist:
    :return: ttable = add_list_to_table(ttable,tlist)
    '''
    
    irow = ttable.ntable
    for i in range(tlist.n):
        
        ttable = set_val_in_table(ttable, tlist.vals[i], irow, tlist.names[i], tlist.types[i])
        
    # end for
    return ttable
# end def
def insert_list_to_table(ttable: TTable,tlist: TList,irow: int):
    '''
    
    :param ttable:
    :param tlist:
    :param irow:
    :return: ttable insert_list_to_table(ttable,tlist,irow)
    '''
    if irow > ttable.ntable-1:
        return add_list_to_table(ttable,tlist)
    else:
        irow = max(irow,0)
        ttable.table.insert(irow,tlist.vals)
        ttable.ntable += 1
        return ttable
    # end if
# end def
def add_data_set_to_table(ttable: TTable, data_set: list):
    '''

    :param ttable:
    :param data_set:
    :return: ttable = add_data_set_to_table(ttable,data_set)
    '''

    if ttable.n != len(data_set):
        raise Exception(f"add_data_set_to_table: ttable hat n = {ttable.n} Spalten, und data_set hat n = {len(data_set)}  ungleich Daten-länge")
    else:
        ttable.table.append(data_set)
        ttable.ntable += 1
    # end if
    return ttable
# end def
def add_row_liste_to_table(ttable, name,add_row_listeraw,type):
    '''

     Hier wird eine Spalte hinzugefügt
    :param ttable:
    :param name:
    :param liste:
    :param type:
    :return: ttable = add_row_liste_to_table(ttable, name,add_row_liste,type)

    '''
    if isinstance(add_row_listeraw,list):
        add_row_liste = add_row_listeraw
    else:
        add_row_liste = [add_row_listeraw for i in range(ttable.ntable)]
    # end if
    n = len(add_row_liste)
    
    if check_name_from_table(ttable,name):   # Werte ersetzen
        
        index =  get_index_from_table(ttable,name)
        
        for irow in range(ttable.ntable):
            if irow < n:
                ttable = set_val_in_table(ttable,add_row_liste[irow],irow,index,type)
            # end if
        # end if
    else:   # wert anhängen
    
        for irow in range(ttable.ntable):
            
            liste = ttable.table[irow]
            
            if irow < n:
                liste.append(add_row_liste[irow])
            else:
                liste.append(None)
            # end if
            ttable.table[irow] = liste
        # end for
    
        ttable.names.append(name)
        ttable.units.append("")
        ttable.types.append(type)
        ttable.n += 1
    # end if
    
    return ttable
# end def
def erase_irows_in_table(ttable,irow_erase_list):
    '''
    
    :param ttable:
    :param irow_erase_list:
    :return: ttable = erase_irows_in_table(ttable,irow_erase_list)
             ttable = erase_irows_in_table(ttable,irow)
    '''


    if isinstance(irow_erase_list,int):
        irow_erase_list = [irow_erase_list]
    # end if
    
    irow_erase_list.sort(reverse=True)
    
    for irow in irow_erase_list:
        if irow < ttable.ntable:
            del ttable.table[irow]
            ttable.ntable -= 1
        # end if
    # end for
    return ttable
# end def
def sort_col_in_table(ttable,name,aufsteigend=1):
    '''
    
    :param ttable:
    :param name:
    :param aufsteigend:
    :return:    ttable = sort_col_in_table(ttable,name,aufsteigend=1)
                ttable = sort_col_in_table(ttable,name)
                ttable = sort_col_in_table(ttable,index,aufsteigend=1)
                ttable = sort_col_in_table(ttable,index)
 
    '''
    
    if len(ttable.table) == 0:
        raise Exception(
            f"Error sort_col_in_table: ttable = {ttable} is leer")
    # end if
    
    if isinstance(name, int):
        index = name
        if index >= ttable.n:
            index = ttable.n - 1
        # end if
    else:
        index = get_index_from_table(ttable, name)
    # end if
    
    ttable.table = hlist.sort_list_of_list(ttable.table, index, aufsteigend=aufsteigend)
    
    return ttable
# end def
def transform_icol_list(tlist,new_name_list):
    '''

    Vertausche Spalten nach neuer Namesliste

    :param tlist:
    :param new_name_list:
    :return: tlist  = transform_icol_list(tlist,new_name_list)
    '''
    types_new = []
    units_new = []
    index_list = []
    for new_name in new_name_list:
        index = get_index_from_list(tlist, new_name)
        index_list.append(index)
        types_new.append(tlist.types[index])
        units_new.append(tlist.units[index])
    # end for
    
    vals = tlist.vals
    vals_new = []
    for i in index_list:
        vals_new.append(vals[i])
    # end for
    
    return build_list(new_name_list, vals_new, types_new,types_store=None,units=units_new)
# end def
def transform_type_list(tlist,new_type_list):
    '''
    
    :param tlist:
    :param new_type_list:
    :return: tlist  = transform_type_list(tlist,new_type_list)
    '''
    if len(new_type_list) != tlist.n:
        raise Exception(
            f"Error transform_type_list: tlist.n: {tlist.n} != len(new_type_list): {len(new_type_list)}")
    # end def
    
    vals = tlist.vals
    for icol in range(tlist.n):
        val_new = get_val_from_list(tlist, icol, new_type_list[icol])
        if vals[icol] != val_new:
            tlist = set_val_in_list(tlist, val_new, icol)
        # end if
    # end for
    tlist.types = new_type_list
    return tlist
# end def


def transform_icol_table(ttable,new_name_list):
    '''
    Vertausche Spalten nach neuer Namesliste
    :param ttable:
    :param new_name_list:
    :return: ttable = transform_icol_table(ttable,new_name_list)
    '''
    
    
    types_new = []
    index_list = []
    units_new = []
    for new_name in new_name_list:
        index = get_index_from_table(ttable, new_name)
        index_list.append(index)
        types_new.append(ttable.types[index])
        units_new.append(ttable.units[index])
    # end for
    
    table_new = []
    for irow in range(ttable.ntable):
        
        vals = ttable.table[irow]
        vals_new = []
        for i in index_list:
            vals_new.append(vals[i])
        # end for
        table_new.append(vals_new)
    # end for
    
    return build_table(new_name_list,table_new,types_new,None,units_new)
# end def
def transform_type_table(ttable,new_type_list):
    '''
    
    :param ttable:
    :param new_type_list:
    :return: ttable = transform_type_table(ttable,new_type_list)
    '''
    if len(new_type_list) != ttable.n:
        raise Exception(
            f"Error transform_type_table: ttable.n: {ttable.n} != len(new_type_list): {len(new_type_list)}")
    # end def
    
    for irow in range(ttable.ntable):
        
        vals = ttable.table[irow]
        for icol in range(ttable.n):
            val_new = get_val_from_table(ttable,irow,icol,new_type_list[icol])
            if vals[icol] != val_new:
                ttable = set_val_in_table(ttable,val_new,irow,icol)
            # end if
        # end for
    # end for
    ttable.types = new_type_list
    return ttable
# end def
def is_table(ttable):
    '''
    
    :param ttable:
    :return: flag = is_table(ttable)
    '''
    flag = False
    
    if hasattr(ttable,'names') \
        and hasattr(ttable,'table') \
        and hasattr(ttable,'types') \
        and hasattr(ttable, 'n') \
        and hasattr(ttable,'ntable'):
        
        if isinstance(ttable.names,list) \
            and isinstance(ttable.table,list) \
            and isinstance(ttable.types,list) \
            and isinstance(ttable.n,int) \
            and isinstance(ttable.ntable,int):
            
            flag = True
        # end if
    # end if
    return flag
# end def
def is_list(tlist):
    '''

    :param ttable:
    :return: flag = is_list(tlist)
    '''
    flag = False
    
    if hasattr(tlist, 'names') \
        and hasattr(tlist, 'vals') \
        and hasattr(tlist, 'types') \
        and hasattr(tlist, 'n'):
        
        if isinstance(tlist.names, list) \
            and isinstance(tlist.vals, list) \
            and isinstance(tlist.types, list) \
            and isinstance(tlist.n, int):
            flag = True
        # end if
    # end if
    return flag
# end def
def find_value_in_list_list(tlist,valfind,type=None):
    '''
    
    :param tlist:
    :param val:
    :param type:
    :return: index  = find_value_in_list(tlist,val)
             index  = find_value_in_list(tlist,val,type)
    '''
    
    for index,val in enumerate(tlist.vals):
        
        if isinstance(val,list):
            val_list = val
            
            for val in val_list:
                
                if type:
                    (status, wert) = htype.type_transform(val, tlist.types[index], type)
                
                    if status != hdef.OKAY:
                        raise Exception(
                            f"Error find_value_in_list_list: type_transform for tlist.vals[{index}] = {val} not possible from ttable.types[{index}] = {tlist.types[index]} to type={type} for variable = {tlist.names[index]}")
                    else:
                        val = wert
                    # end if
                # end if
                
                if valfind == val:
                    return index
                # end if
            # end for
        else:
            
            if type:
                (status, wert) = htype.type_transform(val, tlist.types[index], type)
                
                if status != hdef.OKAY:
                    raise Exception(
                        f"Error find_value_in_list_list: type_transform for tlist.vals[{index}] = {val} not possible from ttable.types[{index}] = {tlist.types[index]} to type={type} for variable = {tlist.names[index]}")
                else:
                    val = wert
                # end if
            # end if
            if valfind == val:
                return index
            # end if
        # end if
        
    # end for
    return None
# end def
def add_table_to_table(ttable,ttableadd):
    '''
    
    :param table:
    :param tableadd:
    :return: ttable = add_table_to_table(table,tableadd)
    '''

    if (ttable.names == ttableadd.names) and (ttable.types == ttableadd.types):
        
        ttable.table += ttableadd.table
        ttable.ntable += ttableadd.ntable
    else:
        
        raise Exception(
            f"Error add_table_to_table: not programmed")
    # end if
    
    return ttable
# end def
def write_table_to_csv(ttable,filename):
    """

    :param ttable:
    :param filename:
    :return: status = write_table_to_csv(ttable,filename)
    """


    csv_data = []
    for row in ttable.table:
        csv_row = []
        for icol,_ in enumerate(ttable.names):

            if icol < len(row):
                (status,strval) = htype.type_transform(row[icol],ttable.types[icol],"str")
                if status != hdef.OKAY:
                    strval = "NN"
                # end if
            else:
                strval = "NN"
            # end if
            csv_row.append(strval)
        # end ofr
        csv_data.append(csv_row)
    # end for

    if table_has_units(ttable):
        status = hio.write_csv_file_header_units_data(filename, ttable.names,ttable.units, csv_data, delim=";")
    else:
        status = hio.write_csv_file_header_data(filename, ttable.names, csv_data, delim=";")

    return status
# end def
def write_table_to_excel(ttable,filename):
    """

    :param ttable:
    :param filename:
    :return: status = write_table_to_excel(ttable,filename)
    """


    csv_data = []
    for row in ttable.table:
        csv_row = []
        for icol,_ in enumerate(ttable.names):

            if icol < len(row):
                (status,strval) = htype.type_transform(row[icol],ttable.types[icol],"str")
                if status != hdef.OKAY:
                    strval = "NN"
                # end if
            else:
                strval = "NN"
            # end if
            csv_row.append(strval)
        # end ofr
        csv_data.append(csv_row)
    # end for

    if table_has_units(ttable):
        status = hio.write_excel_file_header_units_data(filename, ttable.names,ttable.units, csv_data)
    else:
        status = hio.write_excel_file_header_data(filename, ttable.names, csv_data)

    return status
# end def
def save(t: TVal|TList|TTable,filename:str):
    """
    return (status,errtext) = save(ttable,filename)
    """
    status = hdef.OKAY
    errtext = ""

    yaml_obj = hio.DataYaml(filename)
    if yaml_obj.get_status() != hdef.OKAY:
        status = hdef.NOT_OKAY
        errtext = f"File : {filename} konnte nicht erstellt werden errtext: {yaml_obj.get_errtext()}"
        return (status,errtext)
    # end if

    yaml_obj.set_data(vars(t))
    if yaml_obj.get_status() != hdef.OKAY:
        status = hdef.NOT_OKAY
        errtext = f"File : {filename} konnte nicht erstellt werden errtext: {yaml_obj.get_errtext()}"
        return (status,errtext)
    # end if

    yaml_obj.save()
    if yaml_obj.get_status() != hdef.OKAY:
        status = hdef.NOT_OKAY
        errtext = f"File : {filename} konnte nicht erstellt werden errtext: {yaml_obj.get_errtext()}"
        return (status,errtext)
    # end if
    return (status,errtext)
# end def
def table_has_units(ttable):

    if ttable.units is None:
        return False
    for unit in ttable.units:
        if unit is None:
            return False
        # end if
        if len(unit) > 0:
            return True
        # end if
    # end ofr
    return False
# end def