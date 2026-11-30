from app.database.database import db
from app.repositories.collections import step

account_creation_steps = [

    {

        "code": "MI_CC_01",
        "service_name": "Meu INSS",
        "message": "Você tem o Meu INSS no celular?",
        "options": [

            {
                "text": "Sim, já tenho",
                "next step": "MI_CC_02"
            }, 

            {
                "text": "Não tenho",
                "next step": "MI_CC_09"
            },

            {
                "text": "Voltar à pergunta anterior",
            },


        ]

    },

    {

        "code": "MI_CC_02",
        "service_name": "Meu INSS",
        "message": "Você já entrou na sua conta Gov.br?",
        "options": [

            {
                "text": "Sim, já entrei",
                "next step": "MI_CC_20"
            }, 

            {
                "text": "Ainda não",
                "next step": "MI_CC_07"
            },

            {
                "text": "Voltar à pergunta anterior",
            },


        ]

    },

    {

        "code": "MI_CC_06",
        "service_name": "Meu INSS",
        "message": "Espero ter ajudado! Se precisar novamente, estarei por aqui. Até a próxima!",
        "options": [

            {
                "text": "Avaliar tutorial",
                "next step": "MI_CC_12" 
            }, 

            {
                "text": "Voltar para a página inicial",
                "next step": "MENU"
            }, 


        ]

    },

    {

        "code": "MI_CC_07",
        "service_name": "Meu INSS",
        "message": "Você precisa de ajuda para fazer login na sua conta do Gov.br?",
        "options": [

            {
                "text": "Sim, preciso de ajuda",
                "next step": "MI_CC_08"
            }, 

            {
                "text": "Não, consigo entrar",
                "next step": "MI_CC_20"
            }, 

            {
                "text": "Voltar à pergunta anterior",
            }, 


        ]

    },

    {

        "code": "MI_CC_08",
        "service_name": "Meu INSS",
        "message": "Ótimo! No vídeo, você verá passo a passo como entrar na sua conta Gov.br pelo aplicativo.",
        "video_path": "videos/Criar_conta_gov.mp4",
        "next step": "MI_CC_20"

    },

    {

        "code": "MI_CC_09",
        "service_name": "Meu INSS",
        "message": "Sem problemas! Vamos te ajudar a baixar o Meu INSS. Qual celular você usa?",
        "options": [

            {
                "text": "Motorola",
                "next step": "MI_CC_10"
            }, 

            {
                "text": "Samsung",
                "next step": "MI_CC_16"
            }, 

            {
                "text": "iPhone",
                "next step": "MI_CC_11"
            }, 

            {
                "text": "Voltar à pergunta anterior",
            }, 


        ]

    },

    {

        "code": "MI_CC_10",
        "service_name": "Meu INSS",
        "message": "Certo! Abaixo, você encontrará um vídeo com o passo a passo para baixar o aplicativo Meu INSS no Motorola.",
        "video_path": "videos/Baixar_meu_inss_android.mp4",
        "options": [

            {
                "text": "Continuar",
                "next step": "MI_CC_21"
            }, 

            {
                "text": "Voltar à pergunta anterior",
            }, 


        ]

    },

    {

        "code": "MI_CC_16",
        "service_name": "Meu INSS",
        "message": "Certo! Abaixo, você encontrará um vídeo com o passo a passo para baixar o aplicativo Meu INSS no Samsung.",
        "video_path": "videos/Baixar_meu_inss_android.mp4",
        "options": [

            {
                "text": "Continuar",
                "next step": "MI_CC_21"
            }, 

            {
                "text": "Voltar à pergunta anterior",
            }, 


        ]

    },

    {

        "code": "MI_CC_11",
        "service_name": "Meu INSS",
        "message": "Certo! Abaixo, você encontrará um vídeo com o passo a passo para baixar o aplicativo Meu INSS no iPhone.",
        "video_path": "videos/Baixar_meu_inss_apple.mp4",
        "next step": "MI_CC_21"

    },

    {

        "code": "MI_CC_21",
        "service_name": "Meu INSS",
        "message": "Você já tem conta no Gov.br?",
        "options": [

            {
                "text": "Sim, já tenho",
                "next step": "MI_CC_20"
            },

            {
                "text": "Não tenho",
                "next step": "MI_CC_24"
            },

            {
                "text": "Voltar à pergunta anterior",
            },


        ]

    },

    {

        "code": "MI_CC_24",
        "service_name": "Meu INSS",
        "message": "Quer ver o vídeo de como criar a conta do Gov.br?",
        "options": [

            {
                "text": "Sim, ver o vídeo",
                "next step": "MI_CC_23"
            },

            {
                "text": "Não, obrigado",
                "next step": "MI_CC_20"
            },

            {
                "text": "Voltar à pergunta anterior",
            },


        ]

    },

    {

        "code": "MI_CC_23",
        "service_name": "Meu INSS",
        "message": "Ótimo! Abaixo, você encontrará um vídeo com o passo a passo para criar sua conta no Gov.br.",
        "video_path": "videos/Criar_conta_gov.mp4",
        "next step": "MI_CC_20"

    },

    {

        "code": "MI_CC_22",
        "service_name": "Meu INSS",
        "message": "Você quer ajuda para fazer login?",
        "options": [

            {
                "text": "Sim, quero ajuda",
                "next step": "MI_CC_20"
            },

            {
                "text": "Não, obrigado",
                "next step": "MI_CC_06"
            },

            {
                "text": "Voltar à pergunta anterior",
            },


        ]

    },

    {

        "code": "MI_CC_20",
        "service_name": "Meu INSS",
        "message": "Certo! Abaixo, você encontrará um vídeo com o passo a passo para entrar na sua conta do Meu INSS.",
        "video_path": "videos/Entrar_conta_meu_inss.mp4",
        "next step": "MI_CC_06"

    },

    {

        "code": "MI_CC_12",
        "service_name": "Meu INSS",
        "message": "Qual nota você daria para este tutorial?",
        "options": [

            {
                "text": "Enviar",
                "next step": "MI_CC_13"
            }, 

            {
                "text": "Voltar à pergunta anterior",
            }, 


        ]

    },

    {

        "code": "MI_CC_13",
        "service_name": "Atende+",
        "message": "Avaliação enviada com sucesso!",
        "show_with_next": True,
        "next step": "MI_CC_14"

    },

    
    {

        "code": "MI_CC_14",
        "service_name": "Atende+",
        "message": "Obrigado por ajudar a melhorar o Guia Fácil",
        "options": [

            {
                "text": "Voltar para a página inicial",
                "next step": "MENU"
            }, 


        ]

    }

]

for documento in account_creation_steps:
    step.replace_one(
        {"code": documento["code"]},
        documento,
        upsert=True,
    )

step.delete_many({"code": {"$in": ["MI_CC_03", "MI_CC_04", "MI_CC_05", "MI_CC_15", "MI_CC_19"]}})
