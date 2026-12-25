class Solution {
    private int n;
    private int allMask;
    private int evenMask;
    private int oddMask;
    private int mask4;
    private HashMap<Integer,Long>dp;
    public int flipLights(int n, int presses) {
        n=Math.min(n,6);
        allMask=(1<<n)-1;
        evenMask=0;
        for(int i=1;i<n;i+=2){
            evenMask|=(1<<i);
        }
        oddMask=0;
        for(int i=0;i<n;i+=2){
            oddMask|=(1<<i);
        }
        mask4=0;
        for(int i=0;i<n;i+=3){
            mask4|=(1<<i);
        }
        dp=new HashMap<>();
        int start=allMask;
        long reach=solve(presses,start);
        return Long.bitCount(reach);
    }
    public long solve(int left,int state){
        if(left==0){
            return 1L<<state;
        }

        int key=(left<<6)|state;
        if(dp.containsKey(key)){
            return dp.get(key);
        }

        long res=0;
        res|=solve(left-1,state^allMask);
        res|=solve(left-1,state^evenMask);
        res|=solve(left-1,state^oddMask);
        res|=solve(left-1,state^mask4);

        dp.put(key,res);
        return res;
    }

}