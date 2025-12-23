#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[2]:


arr_2d =np.linspace(1,5,12).reshape(4,3)
arr_2d


# In[3]:


sns.heatmap(arr_2d)


# In[41]:


global_warming=pd.read_csv("/Users/pritamkumarsaha/Downloads/Who_is_responsible_for_global_warming.csv")
global_warming


# In[42]:


global_warming=global_warming.drop(columns=["Country Code" ,"Indicator Name","Indicator Code"],axis=1).set_index("Country Name")
                                                                                  


# In[43]:


global_warming.head(6)


# In[44]:


plt.figure(figsize=(16,9))
sns.heatmap(global_warming)


# In[45]:


arr_2d


# In[46]:


annot_arr=np.array([['a00','a01','a02'],['a10','a11','a12'],['a20','a21','a22'],['a30','a31','a32']])
annot_arr


# In[47]:


sns.heatmap(arr_2d,annot=annot_arr,fmt='s')


# In[48]:


plt.figure(figsize=(16,9))
annot_kws={"fontsize":10,
          "fontstyle":"italic",
          "color":"k",
         # "alpha":"v",
          "rotation":90,
          "verticalalignment":"center",
          "backgroundcolor":"w"}
sns.heatmap(global_warming,cmap="coolwarm",annot=False,annot_kws=annot_kws)


# In[49]:


sns.heatmap(global_warming,cmap="coolwarm",annot_kws=annot_kws,linecolor="k",cbar=False,xticklabels=False,yticklabels=False)


# In[50]:


plt.figure(figsize=(14,14))
cbar_kws={"orientation":"horizontal",
         "shrink":1,
         "extend":"max",
         "extendfrac":0.1,
         "ticks":np.arange(0,22),
         "drawedges":True}
sns.heatmap(global_warming,cbar_kws=cbar_kws)


# In[51]:


# change the shape of each cell in a square with squre parameter
 
plt.figure(figsize=(16,9))
 
sns.heatmap(global_warming, linewidths = 1, square= True)


# In[52]:


plt.figure(figsize=(16,9))
 
country_code = ['USA', 'GBR', 'IND', 'CHN', 'RUS', 'AUS', 'FRA', 'DEU', 'CAN', 'BRA', 'ARG', 'PAK', 'NPL', 'BGD', 'JPN']
 
sns.heatmap(global_warming, yticklabels = country_code)


# In[53]:


plt.figure(figsize=(10,8))
 
sns.heatmap(global_warming, xticklabels = False, yticklabels = False, cbar=False, linecolor="w", linewidths=1) 


# In[54]:


# multiple heatmaps using subplots
plt.figure(figsize=(30,10))
 
plt.subplot(1,3,1) # first heatmap
sns.heatmap(global_warming,  cbar=False, linecolor="w", linewidths=1) 
 
plt.subplot(1,3,2) # second heatmap
sns.heatmap(global_warming,  cbar=False, linecolor="k", linewidths=1) 
 
plt.subplot(1,3,3) # third heatmap
sns.heatmap(global_warming,  cbar=False, linecolor="y", linewidths=1) 
 
plt.show()


# In[55]:


# set seaborn heatmap title, x-axis, y-axis label and font size
 
plt.figure(figsize=(16,9))
 
ax = sns.heatmap(global_warming)
 
ax.set(title="Heatmap",
      xlabel="Years",
      ylabel="Country Name",)
 
sns.set(font_scale=2) # set fontsize 2


# In[56]:


# Heatmap with keyword arguments (kwargs) parameter
 
plt.figure(figsize = (16,9))
 
kwargs = {'alpha':.9,'linewidth':10, 'linestyle':'--', 'rasterized':False, 'edgecolor':'w',  "capstyle":'projecting',}
 
ax = sns.heatmap(global_warming,**kwargs)


# In[57]:


# sns heatmap correlation
 
plt.figure(figsize=(16,9))
 
sns.heatmap(global_warming.corr(), annot = True)


# In[58]:


# Upper triangle heatmap
 
plt.figure(figsize=(16,9))
 
corr_mx = global_warming.corr() # correlation matrix
 
matrix = np.tril(corr_mx) # take lower correlation matrix
 
sns.heatmap(corr_mx, mask=matrix)


# In[59]:


# Lower triangle heatmap
 
plt.figure(figsize=(16,9))
 
corr_mx = global_warming.corr() # correlation matrix
 
matrix = np.triu(corr_mx) # take upper correlation matrix
 
sns.heatmap(corr_mx, mask=matrix)

