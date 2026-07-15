import { Card, Form, Switch } from "antd";

import { FilterOutlined } from "@ant-design/icons";

export default function PermissionCard() {
  return (
    <Card
      title={
        <>
          <FilterOutlined /> Trade Permissions
        </>
      }
    >
      <Form.Item
        label="Allow Buy Orders"
        name="allow_buy"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>

      <Form.Item
        label="Allow Sell Orders"
        name="allow_sell"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>

      <Form.Item
        label="Allow News Trading"
        name="allow_news_trading"
        valuePropName="checked"
      >
        <Switch />
      </Form.Item>
    </Card>
  );
}