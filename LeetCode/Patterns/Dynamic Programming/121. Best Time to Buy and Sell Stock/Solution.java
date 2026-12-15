class Solution {
    public int maxProfit(int[] prices) 
    {
       int min_price = Integer.MAX_VALUE;
       int profit = 0, max_profit = 0;
       for(int price : prices)
       {
            if(min_price > price)
                min_price = price;

            profit = price - min_price;

            if (profit > max_profit)
                max_profit = profit;
       }
       return max_profit;
    }
}