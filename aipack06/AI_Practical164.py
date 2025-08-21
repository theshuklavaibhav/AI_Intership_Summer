import warnings
warnings.filterwarnings(action="ignore")

# Correlations Matrix Plot
import matplotlib.pyplot as plt
import pandas as pd
import numpy

pd.set_option('display.width', 1000)
pd.set_option('display.max_column', None)

hnames = ['preg', 'plas', 'pres', 'skin',
          'test', 'mass', 'pedi', 'age', 'class']
dataframe = pd.read_csv(filepath_or_buffer='indians-diabetes.data.csv', names=hnames)
correlations = dataframe.corr()
print( correlations)

fig = plt.figure()

subFig = fig.add_subplot(111)
cax = subFig.matshow(correlations,vmin=-1,vmax=1)
fig.colorbar(cax)