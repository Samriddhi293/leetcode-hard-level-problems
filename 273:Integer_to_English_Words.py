class Solution(object):
    def numberToWords(self, num):
        """
        :type num: int
        :rtype: str
        """
        if len(str(num))==0:
            return ""
        if num==0:
            return "Zero"
        a={

            '1000000000':'Billion',
            '1000000':'Million',
            '1000':'Thousand',
            '100':'Hundred',
            '10':'Ten',
            '9':'Nine',
            '8':'Eight',
            '7':'Seven',
            '6':'Six',
            '5':'Five',
            '4':'Four',
            '3':'Three',
            '2':'Two',
            '1':'One',
            '20':'Twenty',
            '30':'Thirty',
            '40':'Forty',
            '50':'Fifty',
            '60':'Sixty',
            '70':'Seventy',
            '80':'Eighty',
            '90':'Ninety',
            '11':'Eleven',
            '12':'Twelve',
            '13':'Thirteen',
            '14':'Fourteen',
            '15':'Fifteen',
            '16':'Sixteen',
            '17':'Seventeen',
            '18':'Eighteen',
            '19':'Nineteen',
        }
        ans=[]
        chunk=[]
        s=str(num)
        while len(s)>0:
            chunk.append(s[-3:])
            s=s[:-3]
        chunk.reverse()    
        for i in range(len(chunk), 0, -1):
            chunks=chunk.pop(0)
            z=int(chunks)
            if z == 0: 
                continue

            if len(chunks)==3:
                
                hundred=z//100
                rem=z%100
                if hundred > 0:
                    ans.append(a[str(hundred)] + ' Hundred')
                if rem>0:
                    if str(rem) in a:
                        ans.append(a[str(rem)])
                    else:
                        ans.append(a[str(rem-rem%10)]+' ' + a[str(rem%10)])
            elif len(chunks)==2:
                z=int(chunks)
                if z>19:
                    p=z%10
                    q=z-p
                    if p > 0:
                        ans.append(a[str(q)] + ' ' + a[str(p)])
                    else:
                        ans.append(a[str(q)])
                                   
                else:
                    ans.append(a[str(z)])
            else:
                ans.append(a[str(int(chunks))])
            
            if i==4:
                ans.append('Billion')
            elif i==3:
                ans.append('Million')
            elif i==2:
                ans.append('Thousand')
            
        return ' '.join(ans)