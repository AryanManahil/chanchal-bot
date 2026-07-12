import { Card, Statistic } from "antd";

interface Props {
  signals: {
    total: number;
  };
}

export default function SignalCards({ signals }: Props) {
  return (
    <Card title="Signals">
      <Statistic
        title="Total Signals"
        value={signals.total}
      />
    </Card>
  );
}