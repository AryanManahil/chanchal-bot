import { Card, Tag } from "antd";

interface Props {
  connected: boolean;
}

export default function MT5Status({ connected }: Props) {
  return (
    <Card title="MT5 Connection">
      {connected ? (
        <Tag color="green">CONNECTED</Tag>
      ) : (
        <Tag color="red">DISCONNECTED</Tag>
      )}
    </Card>
  );
}