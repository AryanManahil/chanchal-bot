import { useEffect } from "react";
import type { FormInstance } from "antd";
import {
    Checkbox,
    Divider,
    Form,
    Input,
    InputNumber,
    Select,
} from "antd";

const { Option } = Select;

export type BotFormValues = {
    name: string;
    symbol: string;
    timeframe: string;

    indicators: string[];
    confirmation_required: number;
};

interface BotFormProps {
    form: FormInstance<BotFormValues>;
    initialValues?: Partial<BotFormValues>;
}

const BotForm = ({
    form,
    initialValues,
}: BotFormProps) => {
    useEffect(() => {
        if (initialValues) {
            form.setFieldsValue(initialValues);
        } else {
            form.resetFields();

            form.setFieldsValue({
                confirmation_required: 2,
                indicators: ["EMA", "RSI"],
            });
        }
    }, [form, initialValues]);

    return (
        <Form<BotFormValues>
            form={form}
            layout="vertical"
        >
            {/* =======================================
                BOT NAME
            ======================================== */}

            <Form.Item
                label="Bot Name"
                name="name"
                rules={[
                    {
                        required: true,
                        message: "Please enter bot name",
                    },
                ]}
            >
                <Input placeholder="Gold Scalper" />
            </Form.Item>

            {/* =======================================
                SYMBOL
            ======================================== */}

            <Form.Item
                label="Symbol"
                name="symbol"
                rules={[
                    {
                        required: true,
                        message: "Please select symbol",
                    },
                ]}
            >
                <Select placeholder="Select Symbol">
                    <Option value="EURUSD">EURUSD</Option>
                    <Option value="GBPUSD">GBPUSD</Option>
                    <Option value="USDJPY">USDJPY</Option>
                    <Option value="XAUUSD">XAUUSD (Gold)</Option>
                    <Option value="BTCUSD">BTCUSD</Option>
                </Select>
            </Form.Item>

            {/* =======================================
                TIMEFRAME
            ======================================== */}

            <Form.Item
                label="Timeframe"
                name="timeframe"
                rules={[
                    {
                        required: true,
                        message: "Please select timeframe",
                    },
                ]}
            >
                <Select placeholder="Select Timeframe">
                    <Option value="M1">M1</Option>
                    <Option value="M5">M5</Option>
                    <Option value="M15">M15</Option>
                    <Option value="M30">M30</Option>
                    <Option value="H1">H1</Option>
                    <Option value="H4">H4</Option>
                    <Option value="D1">D1</Option>
                </Select>
            </Form.Item>

            {/* =======================================
                INDICATORS
            ======================================== */}

            <Form.Item
                label="Indicators"
                name="indicators"
                rules={[
                    {
                        required: true,
                        type: "array",
                        min: 1,
                        message:
                            "Please select at least one indicator",
                    },
                ]}
            >
                <Checkbox.Group style={{ width: "100%" }}>

                    <Divider orientation="left">
                        Trend
                    </Divider>

                    <Checkbox value="EMA">
                        EMA
                    </Checkbox>

                    <Checkbox value="MACD">
                        MACD
                    </Checkbox>

                    <Checkbox value="ADX">
                        ADX
                    </Checkbox>

                    <Divider orientation="left">
                        Momentum
                    </Divider>

                    <Checkbox value="RSI">
                        RSI
                    </Checkbox>

                    <Divider orientation="left">
                        Volatility
                    </Divider>

                    <Checkbox value="ATR">
                        ATR
                    </Checkbox>

                    <Checkbox value="SUPERTREND">
                        SuperTrend
                    </Checkbox>

                    <Divider orientation="left">
                        Structure
                    </Divider>

                    <Checkbox value="SUPPORT_RESISTANCE">
                        Support / Resistance
                    </Checkbox>

                </Checkbox.Group>
            </Form.Item>

            {/* =======================================
                CONFIRMATION
            ======================================== */}

            <Form.Item
                label="Minimum Confirmation Signals"
                name="confirmation_required"
                rules={[
                    {
                        required: true,
                        message:
                            "Please select confirmation count",
                    },
                ]}
            >
                <InputNumber
                    min={1}
                    max={7}
                    style={{ width: "100%" }}
                />
            </Form.Item>

        </Form>
    );
};

export default BotForm;