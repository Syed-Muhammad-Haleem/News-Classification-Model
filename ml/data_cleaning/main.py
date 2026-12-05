import pandas as pd
import Analyzer
import dataTypes_manager
import duplicates_manager
import nullValues_manager
import strings_manager
import saving_manager
import graph
import summery



df=pd.read_json("data/raw_data/Dawn.json")
# Analyzer.analyze_data(df)
# df=dataTypes_manager.manage_dataTypes(df)
# df=nullValues_manager.manage_null_values(df)
# df=duplicates_manager.manages_duplicates(df)
# df=strings_manager.manage_strings(df)
# Analyzer.analyze_data(df)
# df=saving_manager.save_dataframe(df,"Engadget")

# data=summery.get_summary()
# graph.plot_graph(data)
