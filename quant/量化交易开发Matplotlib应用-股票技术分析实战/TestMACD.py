import pandas as pd
import matplotlib.pyplot as plt


from unittest import TestCase

class TestMACD(TestCase):
    def cal_macd(self, df, fastperiod=12, slowperiod=26, signalperiod=9):
        # 计算12日指数加权移动平均线（快速线）
        ewma12 = df['close'].ewm(span=fastperiod, adjust=False).mean()
        # 计算26日指数加权移动平均线（慢速线）
        ewma26 = df['close'].ewm(span=slowperiod, adjust=False).mean()
        # DIF线：快速线减去慢速线
        df['dif'] = ewma12 - ewma26
        # DEA线：DIF的9日指数加权移动平均
        df['dea'] = df['dif'].ewm(span=signalperiod, adjust=False).mean()
        # MACD柱状图：DIF减DEA再乘以2
        df['bar'] = (df['dif'] - df['dea']) * 2
        # 返回包含MACD相关数据的
        return df

    def test_MACD(self):
        file_name = "./数据/demo.csv"
        df = pd.read_csv(file_name)
        df.columns = ["stock_id","date","close","open","high","low","volume"]
        df = df[["date","close","open","high","low","volume"]]
        df["date"] = pd.to_datetime(df["date"])

        df_macd = self.cal_macd(df)
        print(df_macd)

        plt.figure()
        df_macd['dea'].plot(color="red",label='dea')
        df_macd['dif'].plot(color="blue",label='dif')
        plt.legend(loc='best')

        pos_bar = []
        pos_index = []
        neg_bar = []
        neg_index = []

        for index,row in df_macd.iterrows():
            if(row['bar'] > 0) :
                pos_bar.append(row['bar'])
                pos_index.append(index)
            else:
                neg_bar.append(row['bar'])
                neg_index.append(index)

        # 大于0用红色表示
        plt.bar(pos_index,pos_bar,width=0.5,color='red')
        # 小于等于0则用绿色表示
        plt.bar(neg_index,neg_bar,width=0.5,color='green')

        major_index = df_macd.index[df_macd.index]
        major_xtics = df_macd['date'][df_macd.index]
        plt.xticks(major_index,major_xtics)
        plt.setp(plt.gca().get_xticklabels(),rotation=30)

        plt.grid(linestyle='-.')
        plt.title('000001平安银行MACD图')
        plt.rcParams['axes.unicode_minus'] = False
        plt.rcParams['font.sans-serif'] = ['Heiti SC']
        plt.show()

if __name__ == '__main__':
    test = TestMACD()
    test.test_MACD()