
import os,sys

t_path, _ = os.path.split(__file__)
tools_path = t_path + "\\.."
if (tools_path not in sys.path):
    sys.path.append(tools_path)
# endif

import tools.hfkt_def as hdef
import tools.sgui as sgui

import wp_test_base
import time

# param_filename = 'D:/data/wp/wp_test/wp_test_TagesgeldSimulation.yaml'


def run_wp_test_yaml(base_path):


    param_filenames = sgui.abfrage_files( file_types="*.yaml", comment="Waehle Parameter Datei", start_dir='D:/data/wp/wp_test')

    for param_filename in param_filenames:

        time_perf0 = time.perf_counter()

        if param_filename is None or param_filename == "":
            exit(0)
        # end if
        wpobj = wp_test_base.WPTest(base_path=base_path)

        if wpobj.status != hdef.OKAY:
            # print(wpobj.errtext)
            exit(1)
        # end if

        # Parameter
        wpobj.set_param(param_filename=param_filename)

        if wpobj.status != hdef.OKAY:
            # print(wpobj.errtext)
            exit(1)
        # end if

        wpobj.run()

        if wpobj.status != hdef.OKAY:
            # print(wpobj.errtext)
            exit(1)
        # end if

        del wpobj

        time_perf1 = time.perf_counter()
        print(f"Rechenzeit calc_time = {time_perf1 - time_perf0} sec für {param_filename}")

    # end for
    print("alles okay!!!")
# end def