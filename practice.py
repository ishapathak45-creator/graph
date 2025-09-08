import matplotlib.pyplot  as mlt #for graph 
import pandas as pd #for data into table form
import streamlit #for show graph in webapp
#data
a=pd.DataFrame({
    "years":[2011,2012,2013,2014,2015],
    "profit":[12344,7665,65646,868,7665],
    "sales":[2233,3333,3334,5566,8766]
})
fig = mlt.figure()
fig.add_subplot(111,projection="3d")
mlt.plot(a["years"],a["profit"])
mlt.show()
# #figure or 3dplot
# fig=mlt.figure() #fig ek object for sheet
# ax=fig.add_subplot(1,1,1,projection="3d") #subplot uss sheet par bana hua chart (3d chart area)
# #3d scatter/
# ax.scatter(a["years"],a["profit"])
# streamlit.pyplot(mlt)
# #labels
# ax.set_xlabel("years")
# ax.set_ylabel("profit")
