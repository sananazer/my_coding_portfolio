#include<stdio.h>
void quick_sort(int a[],int left,int right)
{
 int i,j,temp,pivot,p;
  if(left<right)
  {
   pivot=a[right];
   i=left-1;
  
   for(j=left;j<right;j++)
   {
    if (a[j]<=pivot)
    {
     i++;
     temp=a[i];
     a[i]=a[j];
     a[j]=temp;
    }
   }
  temp=a[i+1];
  a[i+1]=a[right];
  a[right]=temp;
  p=i+1;
  quick_sort (a,left,p-1);
  quick_sort (a,p+1,right);
  }
}
void merge(int a[],int beg,int mid,int end)
{
 int temp[100];
 int i=beg,j=mid+1,k=beg;
 while(i<=mid&&j<=end)
 {
  if(a[i]<=a[j])
  {
   temp[k++]=a[i++];
  }
  else
  {
   temp[k++]=a[j++];
  }
 }
while(i<=mid)
{
 temp[k++]=a[i++];
}
while(j<=end)
{
 temp[k++]=a[j++];
}
for(i=beg;i<=end;i++)
{
 a[i]=temp[i];
}
}
void merge_sort(int a[],int beg,int end)
{
 if(beg<end)
 {
  int mid=(beg+end)/2;
  merge_sort(a,beg,mid);
  merge_sort(a,mid+1,end);
  merge(a,beg,mid,end);
 }
}
int main()
{
 int a[100],b[100],n,i;
 printf("enter the no.of elements:");
 scanf("%d",&n);
 if(n<1||n>100)
 {
  printf("invalid no.of elements.enter 1 to 100 \n");
  return 1;
 }
 printf("enter the elements:");
 for(i=0;i<n;i++)
 {
  scanf("%d",&a[i]);
  b[i]=a[i];
 }
 quick_sort(a,0,n-1);
 merge_sort(b,0,n-1);
 printf("\n sorted array for quick sort:");
 for(i=0;i<n;i++)
 {
  printf("%d ",a[i]);
 }
 printf("\n sorted array for merge sort:");
 for(i=0;i<n;i++)
 {
  printf("%d ",b[i]);
 }
 printf("\n");
 return 0;
}

  
 
   