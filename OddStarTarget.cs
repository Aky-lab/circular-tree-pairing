using System;
using System.Collections.Generic;
public static class OddStarTarget {
    const int Cap=30;
    // Rooted shapes are parent arrays, the root in position zero.
    // List all multisets of smaller rooted shapes as children in descending index order.
    static void attach(int[] p,int start,int[] child){
        p[start]=0;
        for(int i=1;i<child.Length;i++)p[start+i]=start+child[i];
    }
    static void append(int[] p,int start,int limit,List<int[]> list,int[] last,Action<int[]> emit){
        if(p.Length==start){emit(p);return;}
        for(int i=Math.Min(limit,last[Math.Min(p.Length-start,last.Length-1)]);i>=0;i--){
            var t=list[i];
            attach(p,start,t);
            append(p,start+t.Length,i,list,last,emit);
        }
    }
    static List<int[]> rooted(int max,out int[] last){
        var list=new List<int[]>();last=new int[max+1];last[0]=-1;
        for(int k=1;k<=max;k++){
            append(new int[k],1,list.Count-1,list,last,p=>list.Add((int[])p.Clone()));
            last[k]=list.Count-1;
        }
        return list;
    }
    // Callbacks on separate threads receive a temporary parent array.
    public static void Enumerate(int size,Action<int[]> emit){
        if(size<3||size>Cap)throw new ArgumentException();
        var list=rooted(size/2,out int[] last);
        int unique=last[(size-1)/2];
        var opts=new System.Threading.Tasks.ParallelOptions {MaxDegreeOfParallelism=6};
        System.Threading.Tasks.Parallel.For(0,list.Count,opts,i=>{
            int[] p=new int[size];
            if(i<=unique){
                // One centroid. All branches have size strictly below half.
                attach(p,1,list[i]);
                append(p,1+list[i].Length,i,list,last,emit);
            }else{
                // Two centroids. Join the roots of an unordered pair of half-trees.
                Array.Copy(list[i],p,size/2);
                for(int j=unique+1;j<=i;j++){
                    attach(p,size/2,list[j]);emit(p);
                }
            }
        });
    }
}
