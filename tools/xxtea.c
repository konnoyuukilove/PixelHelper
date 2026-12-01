#include <stdint.h>
#include <stddef.h>
#define MX (((z>>5^y<<2)+(y>>3^z<<4))^((sum^y)+(k[(p&3)^e]^z)))
void decode(uint32_t*v,size_t n,uint32_t*k){uint32_t y=v[0],z,sum,e;unsigned rounds=6+52/n;sum=rounds*0x9e3779b9;size_t p;do{e=(sum>>2)&3;for(p=n-1;p>0;p--){z=v[p-1];y=v[p]-=MX;}z=v[n-1];y=v[0]-=MX;sum-=0x9e3779b9;}while(--rounds);}
void encode(uint32_t*v,size_t n,uint32_t*k){uint32_t z=v[n-1],y,sum=0,e;unsigned rounds=6+52/n;size_t p;do{sum+=0x9e3779b9;e=(sum>>2)&3;for(p=0;p<n-1;p++){y=v[p+1];z=v[p]+=MX;}y=v[0];z=v[n-1]+=MX;}while(--rounds);}
