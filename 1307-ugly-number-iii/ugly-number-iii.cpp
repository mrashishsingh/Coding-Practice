using ll=long long;
class Solution {
public:
    inline ll LCM(int x, int y){
        return (ll)x/gcd(x, y)*y;
    }
    inline ll LCM(int x, int y, int z){
        return LCM(LCM(x, y), z);
    }
    ll a, b, c, ab, bc, ca, abc;
    inline ll cnt0(ll M){
        return M/a+M/b+M/c-M/ab-M/bc-M/ca+M/abc;
    }
    inline ll cnt1(ll M){
        return M/a+M/c-M/ca;
    }
    int nthUglyNumber(int n, int a, int b, int c) {
        if (a>b) swap(a, b);
        if (b>c) swap(b, c);
        if (a>b) swap(a, b);
        int rep=(a==b)+(b==c);
        this->a=a, this->b=b, this->c=c;
        if (rep==2) return a*n;
        ab=LCM(a, b), bc=LCM(b, c), ca=LCM(c, a), abc=LCM(a, b, c); 
        auto cnt=[&](ll M){
            return rep==0?cnt0(M):cnt1(M);
        };
        ll period=cnt(abc);
        auto [Q, R]=lldiv(n, period);
        if (R==0) return Q*abc;
        ll l=a, r=R*l, m, ans=r;
        while (l<=r){
            m=(l+r)>>1;
            if (cnt(m)<R){
                l=m+1;
            }
            else{
                r=m-1;
                ans=m;
            }
        }
        return ans+Q*abc;
    }
};