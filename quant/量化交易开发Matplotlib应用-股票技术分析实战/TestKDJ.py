import pandas as pd
import matplotlib.pyplot as plt

from unittest import TestCase

class TestKDJ(TestCase):
    def cal_kdj(self,df):
        # 计算9日内最低价
        low_list = df['low'].rolling(9,min_periods=9).min()
        low_list.fillna(value=df['low'].expanding().min(),inplace=True)
        # 计算9日内最高价
        high_list = df['high'].rolling(9,min_periods=9).max()
        high_list.fillna(value=df['high'].expanding().max(),inplace=True)
        # 计算RSV值
        rsv = (df['close'] - low_list) / (high_list - low_list) * 100
        # 计算K值
        df['k'] = pd.DataFrame(rsv).ewm(com=2).mean()
        # 计算D值
        df['d'] = df['k'].ewm(com=2).mean()
        # 计算J值
        df['j'] = 3 * df['k'] - 2 * df['d']
        return df

    def test_KDJ(self):
        # 读取股票数据
        file_name = "./数据/demo.csv"
        df = pd.read_csv(file_name)
        df.columns = ["stock_id","date","close","open","high","low","volume"]
        df = df[["date","close","open","high","low","volume"]]
        df["date"] = pd.to_datetime(df["date"])

        # 计算KDJ指标
        df_kdj = self.cal_kdj(df)
        print(df_kdj)

        # 绘制KDJ曲线
        plt.figure()
        df_kdj['k'].plot(color="red",label='k')
        df_kdj['d'].plot(color="yellow",label='d')
        df_kdj['j'].plot(color="blue",label='j')
        plt.legend(loc='best')

        # 设置x轴为日期
        # 设置x轴为日期，仅显示部分刻度以防重叠
        plt.xticks(
            ticks=df_kdj.index[::max(len(df_kdj)//10,2)],
            labels=df_kdj['date'].dt.strftime('%Y-%m-%d')[::max(len(df_kdj)//10,2)],
            rotation=30
        )

        plt.grid(linestyle='-.')
        plt.title('000001平安银行KDJ图')
        # 设置中文字体和负号正常显示
        plt.rcParams['axes.unicode_minus'] = False
        plt.show()

    def testBoll(self):
        import numpy as np
        from matplotlib.pyplot import plot
        from matplotlib.pyplot import show
        # 绘制布林带
        N = 5

        weights = np.ones(N) / N
        print("Weights", weights)

        # 读取收盘价
        c = np.loadtxt('./数据/demo.csv', delimiter=',', usecols=(2,), unpack=True)
        # 计算简单移动平均线
        sma = np.convolve(weights, c)[N - 1:-N + 1]
        deviation = []
        C = len(c)

        # 计算标准差
        for i in range(N - 1, C):
            if i + N < C:
                dev = c[i: i + N]
            else:
                dev = c[-N:]

            averages = np.zeros(N)
            averages.fill(sma[i - N - 1])
            dev = dev - averages
            dev = dev ** 2
            dev = np.sqrt(np.mean(dev))
            deviation.append(dev)

        deviation = 2 * np.array(deviation)
        print(len(deviation), len(sma))
        # 计算上轨和下轨
        upperBB = sma + deviation
        lowerBB = sma - deviation

        c_slice = c[N - 1:]
        # 判断收盘价是否在布林带之间
        between_bands = np.where((c_slice < upperBB) & (c_slice > lowerBB))

        print(lowerBB[between_bands])
        print(c[between_bands])
        print(upperBB[between_bands])
        between_bands = len(np.ravel(between_bands))
        print("Ratio between bands", float(between_bands) / len(c_slice))

        t = np.arange(N - 1, C)
        # 绘制收盘价、均线、上轨、下轨
        plot(t, c_slice, lw=1.0)
        plot(t, sma, lw=2.0)
        plot(t, upperBB, lw=3.0)
        plot(t, lowerBB, lw=4.0)
        show()

if __name__ == '__main__':
    # 运行测试
    test = TestKDJ()
    test.test_KDJ()
    # test.testBoll()