import { Card, Form, Switch } from "antd";

import { SafetyOutlined } from "@ant-design/icons";

export default function EmergencyCard() {
  return (
    <Card
      title={
        <>
          <SafetyOutlined /> Emergency Actions
        </>
      }
    >
      <Form.Item
        label="Close All Positions on Daily Loss"
        name="close_all_on_daily_loss"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>

      <Form.Item
        label="Disable Bot on Daily Loss"
        name="disable_bot_on_daily_loss"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>

      <Form.Item
        label="Close All Positions if MT5 Disconnects"
        name="close_all_on_disconnect"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>
    </Card>
  );
}