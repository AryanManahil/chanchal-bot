import { Card, Statistic } from "antd";

interface Props {
  title: string;
  value: number;
  precision?: number;
}

export default function PerformanceCard({
  title,
  value,
  precision = 2,
}: Props) {
  return (
    <Card>
      <Statistic
        title={title}
        value={value}
        precision={precision}
      />
    </Card>
  );
}