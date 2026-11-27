import oci
config = oci.config.from_file("~/.oci/config", "DEFAULT")

ENDPOINT = "https://inference.generativeai.ap-hyderabad-1.oci.oraclecloud.com"
COMPARTMENT_ID = "ocid1.tenancy.oc1..aaaaaaaap2pyr4epwnuhvm5v6nuy6pgibtlvcky2pdbfwry3megoim4k5a3q"
MODEL_ID = "ocid1.generativeaimodel.oc1.ap-hyderabad-1.amaaaaaask7dceyaaccktjkitpfn3zp3xnkg6yclc6izeahggh2hkwawfjna"

client = oci.generative_ai_inference.GenerativeAiInferenceClient(
    config=config,
    service_endpoint=ENDPOINT,
    retry_strategy=oci.retry.NoneRetryStrategy(),
    timeout=(10, 240),
)

def ask_llm(prompt, max_tokens=1500, temperature=0.3):
    request = oci.generative_ai_inference.models.CohereChatRequest()
    request.message = prompt
    request.max_tokens = max_tokens
    request.temperature = temperature
    request.frequency_penalty = 0
    request.top_p = 0.75
    request.top_k = 0

    details = oci.generative_ai_inference.models.ChatDetails()
    details.serving_mode = oci.generative_ai_inference.models.OnDemandServingMode(
        model_id=MODEL_ID
    )
    details.chat_request = request
    details.compartment_id = COMPARTMENT_ID

    response = client.chat(details)
    return response.data.chat_response.text

if __name__ == "__main__":
    print(ask_llm("Say hello in one line."))