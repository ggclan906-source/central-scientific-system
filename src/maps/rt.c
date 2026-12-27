#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double f;int i;}H; static H*h;static int n=0;
static void push(double f,int i){int k=n++;while(k&&h[(k-1)/2].f>f){h[k]=h[(k-1)/2];k=(k-1)/2;}h[k].f=f;h[k].i=i;}
static H pop(){H r=h[0],x=h[--n];int k=0;for(;;){int c=2*k+1;if(c>=n)break;if(c+1<n&&h[c+1].f<h[c].f)c++;if(h[c].f>=x.f)break;h[k]=h[c];k=c;}h[k]=x;return r;}
/* состояние: клетка * 32 направления; штраф за поворот */
int route(int W,int HH,double c,float*z,float*s,float*mul,int st,int en,double gmax,int*out,int mx){
 int D[32][2],nd=0;for(int a=-4;a<=4;a++)for(int b=-4;b<=4;b++){int x=abs(a),y=abs(b);if(!x&&!y)continue;int p=x,q=y;while(q){int t=p%q;p=q;q=t;}if(p!=1)continue;if(x*x+y*y<4&&0)continue;if(x+y>5)continue;if(nd<32){D[nd][0]=a;D[nd][1]=b;nd++;}}
 long N=(long)W*HH;double*d=malloc(N*nd*8);int*pr=malloc(N*nd*4);char*dn=calloc(N*nd,1);h=malloc(sizeof(H)*N*nd*6);n=0;for(long i=0;i<N*nd;i++){d[i]=1e18;pr[i]=-1;}
 for(int k=0;k<nd;k++){d[(long)st*nd+k]=0;push(0,st*nd+k);}
 int e=-1;while(n){H q=pop();int i=q.i;if(dn[i])continue;dn[i]=1;int u=i/nd,k0=i%nd;if(u==en){e=i;break;}int x=u%W,y=u/W;
  for(int k=0;k<nd;k++){int X=x+D[k][0],Y=y+D[k][1];if(X<0||Y<0||X>=W||Y>=HH)continue;int v=Y*W+X;double L=c*hypot(D[k][0],D[k][1]),g=fabs(z[v]-z[u])/L;if(g>.45)continue;double over=g>gmax?(g-gmax)*45:0;
   double co=(D[k][0]*D[k0][0]+D[k][1]*D[k0][1])/(hypot(D[k][0],D[k][1])*hypot(D[k0][0],D[k0][1]));double a=acos(co>1?1:co<-1?-1:co)*57.3;if(a>125)continue;double sl=(s[u]+s[v])/2;double w=1+ (sl>25?(sl-25)*.12:0)+(sl>38?(sl-38)*.6:0);
   double nw=d[i]+L*(w+over)*(mul[u]+mul[v])/2+(u==st?0:a>20?a*a*.012:0)+g*g*L*20;long t=(long)v*nd+k;if(nw<d[t]){d[t]=nw;pr[t]=i;push(nw,t);}}}
 if(e<0)return 0;int m=0;while(e>=0&&m<mx){out[m++]=e/nd;e=pr[e];}return m;}
