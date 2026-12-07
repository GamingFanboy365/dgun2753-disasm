import sys
src,dst=sys.argv[1],sys.argv[2]
d=open(src,'rb').read()
n=len(d)//16384
h=bytearray(16)
h[0:4]=b'NES\x1a'
h[4]=n&0xff; h[9]=(n>>8)&0xf
mapper=296
h[6]=(mapper&0xf)<<4
h[7]=(mapper&0xf0)|0x08|0x03
h[8]=(mapper>>8)&0xf
h[13]=0x09
h[10]=0x07  # 8 KiB PRG-RAM at $6000 (menu copies code to $6100)
h[11]=0x07  # 8 KiB CHR-RAM ($411D bit 2 mode)
open(dst,'wb').write(bytes(h)+d)
