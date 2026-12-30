import matplotlib.pyplot as plt
from pathlib import Path
sizes=[512,0x78200,0x600,0x200]
assert sum(sizes)==494592
fig,ax=plt.subplots(figsize=(10,3.1),facecolor='#f6f8fa')
ax.set_facecolor('#f6f8fa')
for i,(n,v) in enumerate(zip(['Headers / alignment','.text','.rsrc','.reloc'],sizes)):
 ax.barh(i,v/1024,height=.48,color=['#8193a6','#2163a0','#118576','#bd722c'][i])
 ax.text(-8,i,n,ha='right',va='center',color='#193b5a',fontsize=11)
 ax.text(v/1024+6,i,f'{v:,} B',va='center',fontsize=10,color='#193b5a')
ax.set(xlim=(-155,580),ylim=(3.6,-.6))
ax.axis('off')
ax.set_title('Where the 483 KiB file sits on disk',loc='left',fontweight='bold',color='#142f4b',pad=14,fontsize=15)
fig.text(.126,.035,'Linear scale   /   Raw bytes on disk, including alignment padding',color='#526679')
fig.savefig(Path(__file__).with_name('layout.png'),dpi=150,bbox_inches='tight',pad_inches=.24)
