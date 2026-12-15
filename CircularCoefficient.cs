// PowerShell 7.4+. See Section 11 of the manuscript.
// The two masks of a state refer to the edge columns and the vertex powers.
using System;
using System.Collections.Generic;
using System.Numerics;
using System.Linq;
using Table = System.Collections.Generic.Dictionary<int,int>;

public class CircularCoefficient {
    readonly int n, m, p, all;
    readonly int[] w, pop, sum, inversions;
    readonly int[][] free;
    readonly Dictionary<string,Table> memo = new();
    int[] adj;

    static int Low(int mask) => BitOperations.TrailingZeroCount((uint)mask);
    int Sign(int a, int b) => 1-2*(pop[inversions[a]&b]&1);
    int Mod(int a) => a>=p || a<0 ? (a%p+p)%p : a;
    int Inverse(int a) {
        for(int i=1;i<p;i++) if(a*i%p==1) return i;
        throw new ArgumentException("Noninvertible factorial");
    }

    public CircularCoefficient(int size) {
        n=size; m=n-1; p=2*n+1;
        if(n<2 || n>16 || Enumerable.Range(2,p-2).Any(t => p%t==0))
            throw new ArgumentException("Need 2 <= n <= 16 and 2n+1 prime");
        all=(1<<m)-1;
        w=new int[m]; w[0]=1;
        for(int i=1;i<m;i++) w[i]=w[i-1]*Inverse((2*i)*(2*i+1)%p)%p;
        pop=new int[all+1]; sum=new int[all+1];
        inversions=new int[all+1]; free=new int[all+1][];
        for(int i=0;i<=all;i++){
            int b=i&(i-1), k=Low(i);
            if(i!=0){
                pop[i]=pop[b]+1;
                sum[i]=sum[b]+k;
                inversions[i]=inversions[b]^((1<<k)-1);
            }
            var list=new List<int>();
            for(int j=all^i;j!=0;j&=j-1) list.Add(Low(j));
            free[i]=list.ToArray();
        }
    }

    void Add(Table a, int key, int d) {
        a[key]=Mod(a.GetValueOrDefault(key)+d);
    }
    int Shuffle(int a, int b) => Sign(a>>m,b>>m)*Sign(a&all,b&all);
    Table Product(Table A, Table B, int limit, bool full) {
        if(A.Count>B.Count) (A,B)=(B,A);
        var C=new Table();
        if(full){
            int mask=all|(all<<m);
            foreach(var (a,x) in A) if(x!=0){
                int b=mask^a;
                if(B.TryGetValue(b,out int y)) Add(C,mask,x*y*Shuffle(a,b));
            }
            return C;
        }
        foreach(var (a,x) in A) if(x!=0)
            foreach(var (b,y) in B) if(y!=0 && (a&b)==0){
                int c=a|b;
                if(sum[c>>m]-sum[c&all]<=limit) Add(C,c,x*y*Shuffle(a,b));
            }
        return C;
    }

    // Consume an incoming edge of column k and a vertex of total power b.
    // The part on this vertex equals b minus what its children delivered.
    Table Link(Table A, bool toRoot) {
        var C=new Table();
        foreach(var (a,x) in A) if(x!=0){
            int i=a>>m, j=a&all, d=sum[i]-sum[j];
            if(d>=m) continue;
            foreach(int b in free[j]) if(b>=d){
                int y=x*w[b-d]*Sign(1<<b,j);
                foreach(int k in free[i]) if(k+d>=b && (!toRoot || k+d==b)) {
                    int t=k+d-b;
                    Add(C,a|(1<<(k+m))|(1<<b),y*w[t]*Sign(1<<k,i));
                }
            }
        }
        return C;
    }

    // The same vertex order indexes elements and their incoming edges.
    // Therefore reordering entire child tables gives no sign.
    (string,Table) Compute(int u, int parent, bool toRoot) {
        var children=new List<(string,Table)>();
        for(int t=adj[u]&~(1<<parent);t!=0;t&=t-1)
            children.Add(Compute(Low(t),u,parent==31));
        children.Sort((x,y) => x.Item1.Length==y.Item1.Length
            ? string.CompareOrdinal(x.Item1,y.Item1)
            : y.Item1.Length.CompareTo(x.Item1.Length));
        var key=(toRoot?"{":"(")+string.Join("",children.Select(z=>z.Item1))+")";
        if(parent!=31 && memo.TryGetValue(key,out var saved)) return (key,saved);
        var cur=new Table{{0,1}};
        for(int i=0;i<children.Count;i++)
            cur=Product(cur,children[i].Item2,parent==31?0:m-1,
                        parent==31 && i+1==children.Count);
        if(parent!=31){
            cur=Link(cur,toRoot);
            if(key.Length<8) memo[key]=cur;
        }
        return (key,cur);
    }
    public int Rooted(int[] pa, int root) {
        if(pa.Length!=n || root<0 || root>=n) throw new ArgumentException();
        adj=new int[n];
        for(int i=1;i<n;i++){
            if(pa[i]<0 || pa[i]>=i) throw new ArgumentException("Invalid parent array");
            adj[i]|=1<<pa[i]; adj[pa[i]]|=1<<i;
        }
        return Compute(root,31,false).Item2.GetValueOrDefault(all|(all<<m));
    }

    public static void Run(int n) {
        int total=0;
        var hist=new int[n+1];
        var timer=System.Diagnostics.Stopwatch.StartNew();
        using var pool=new System.Threading.ThreadLocal<CircularCoefficient>(
            ()=>new CircularCoefficient(n));
        void Check(int[] pa) {
            int r=0;
            while(r<n && pool.Value.Rooted(pa,r)==0) r++;
            lock(hist){
                if(r==n) Console.WriteLine("FAIL "+string.Join(",",pa));
                hist[r]++;
                if(++total%250==0) Console.WriteLine($"{n} {total} {timer.Elapsed}");
            }
        }
        if(n==2) Check(new[]{0,0}); else OddStarTarget.Enumerate(n,Check);
        Console.WriteLine($"n={n} prime={2*n+1} total={total} bad={hist[n]} "+
            $"first={string.Join(",",hist)} {timer.Elapsed}");
    }

    public static void Samples(string path) {
        using var file=new System.IO.StreamWriter(path,false);
        foreach(int n in new[]{2,3,5,6,8}){
            var calc=new CircularCoefficient(n);
            void Write(int[] pa){
                lock(file){
                    var data=Enumerable.Range(0,n).Select(r=>calc.Rooted(pa,r));
                    file.WriteLine(string.Join(" ",pa)+" "+string.Join(" ",data));
                }
            }
            if(n==2) Write(new[]{0,0});
            else if(n==8) Write(new[]{0,0,1,1,2,2,0,6});
            else OddStarTarget.Enumerate(n,Write);
        }
    }
}
