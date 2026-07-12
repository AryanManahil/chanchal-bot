import { useEffect, useState } from "react";
import { Row, Col, Spin } from "antd";

import { getDashboard } from "../api/dashboard";

import AccountCards from "../components/dashboard/AccountCards";
import BotCards from "../components/dashboard/BotCards";
import TradeCards from "../components/dashboard/TradeCards";
import SignalCards from "../components/dashboard/SignalCards";
import EquityChart from "../components/dashboard/EquityChart";
import MT5Status from "../components/dashboard/MT5Status";
import PerformanceCard from "../components/dashboard/PerformanceCard";
import RecentTrades from "../components/dashboard/RecentTrades";

type DashboardData = {
  account: {
    balance: number;
    equity: number;
    profit: number;
    margin: number;
    free_margin: number;
  };

  bots: {
    total: number;
    running: number;
    stopped: number;
  };

  trades: {
    total: number;
    open: number;
    closed: number;
    profit: number;
    win_rate: number;
  };

  signals: {
    total: number;
  };
};

export default function Dashboard() {
  const [data, setData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboard();
  }, []);

  const loadDashboard = async () => {
    try {
      setLoading(true);

      const res = await getDashboard();

      setData(res);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading || !data) {
    return (
      <div
        style={{
          height: "70vh",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        <Spin size="large" />
      </div>
    );
  }

  const equityData = [
    { date: "Mon", equity: data.account.equity - 50 },
    { date: "Tue", equity: data.account.equity - 25 },
    { date: "Wed", equity: data.account.equity - 10 },
    { date: "Thu", equity: data.account.equity + 5 },
    { date: "Fri", equity: data.account.equity },
  ];

  const recentTrades = [
    {
      symbol: "EURUSD",
      type: "BUY",
      lot: 0.1,
      profit: 12.5,
    },
    {
      symbol: "GBPUSD",
      type: "SELL",
      lot: 0.2,
      profit: -5.2,
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      {/* Account */}
      <AccountCards account={data.account} />

      {/* Equity + MT5 */}
      <Row gutter={[16, 16]} style={{ marginTop: 20 }}>
        <Col xs={24} lg={18}>
          <EquityChart data={equityData} />
        </Col>

        <Col xs={24} lg={6}>
          <MT5Status connected={true} />
        </Col>
      </Row>

      {/* Overview */}
      <Row gutter={[16, 16]} style={{ marginTop: 20 }}>
        <Col xs={24} md={8}>
          <BotCards bots={data.bots} />
        </Col>

        <Col xs={24} md={8}>
          <TradeCards trades={data.trades} />
        </Col>

        <Col xs={24} md={8}>
          <SignalCards signals={data.signals} />
        </Col>
      </Row>

      {/* Performance */}
      <Row gutter={[16, 16]} style={{ marginTop: 20 }}>
        <Col span={24}>
          <PerformanceCard trades={data.trades} />
        </Col>
      </Row>

      {/* Recent Trades */}
      <Row gutter={[16, 16]} style={{ marginTop: 20 }}>
        <Col span={24}>
          <RecentTrades trades={recentTrades} />
        </Col>
      </Row>
    </div>
  );
}