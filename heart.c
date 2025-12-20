#include<stdio.h>
#include<math.h>
int main(){
  double x,y, aspect=2.0;
  for (y=3;y>=-3;y-=0.05){
    for (x=-3;x<=3;x+=0.03){
      double xs = x/aspect;
      double f= pow(xs*xs+y*y-1,3)-xs*xs*pow(y,3);
      if(f<=0)
        putchar('s');
      else
        putchar(' ');
    }
     putchar('\n');
  }
  return 0;
}
