import { Card, Typography } from "antd";

const { Title, Paragraph } = Typography;

export default function Profile() {
  return (
    <Card>
      <Title level={2}>Profile</Title>

      <Paragraph>
        User profile information will be available here.
      </Paragraph>
    </Card>
  );
}