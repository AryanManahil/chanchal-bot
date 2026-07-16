import {
    Modal,
    Form,
    message,
} from "antd";

import {
    useState,
} from "react";

import BotForm from "./BotForm";

import type {
    BotFormValues,
} from "./BotForm";

import {
    createBot,
    updateBot,
} from "../../api/bots";


export interface Bot {
    id: number;

    name: string;

    symbol: string;

    timeframe: string;

    indicators: string[];

    confirmation_required: number;
}


interface Props {

    open: boolean;

    onClose: () => void;

    onSuccess: () => void;

    bot?: Bot | null;
}



export default function BotModal({

    open,

    onClose,

    onSuccess,

    bot,

}: Props) {


    const [form] =
        Form.useForm<BotFormValues>();


    const [
        loading,
        setLoading,
    ] = useState(false);



    const isEdit =
        Boolean(bot);



    const handleOk = async () => {

        try {

            const values =
                await form.validateFields();


            setLoading(true);



            if (isEdit && bot) {


                await updateBot(
                    bot.id,
                    values,
                );


                message.success(
                    "Bot updated successfully",
                );


            } else {


                await createBot(
                    values,
                );


                message.success(
                    "Bot created successfully",
                );

            }



            form.resetFields();


            onSuccess();


            onClose();



        } catch (error) {


            console.error(
                "Bot save error:",
                error,
            );


            message.error(
                "Failed to save bot",
            );


        } finally {


            setLoading(false);

        }

    };



    const handleCancel = () => {

        form.resetFields();

        onClose();

    };



    return (

        <Modal

            open={open}

            destroyOnClose

            title={
                isEdit
                    ? "Edit Bot"
                    : "Create Bot"
            }


            okText={
                isEdit
                    ? "Update"
                    : "Create"
            }


            confirmLoading={loading}


            onOk={handleOk}


            onCancel={handleCancel}

        >

            <BotForm

                form={form}

                initialValues={
                    bot
                        ? {
                            name: bot.name,
                            symbol: bot.symbol,
                            timeframe: bot.timeframe,
                            indicators: bot.indicators,
                            confirmation_required:
                                bot.confirmation_required,
                        }
                        : undefined
                }

            />

        </Modal>

    );
}