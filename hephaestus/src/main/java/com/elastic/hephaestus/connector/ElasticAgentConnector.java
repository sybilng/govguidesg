package com.elastic.hephaestus.connector;

import org.springframework.core.ParameterizedTypeReference;
import org.springframework.http.*;
import org.springframework.web.client.RestTemplate;

import java.net.URI;
import java.util.Map;

public class ElasticAgentConnector {
    public static final String elasticAgentBaseUrl = "https://my-elasticsearch-project-cb9be7.kb.us-central1.gcp.elastic.cloud/api/agent_builder/converse";
    private final String elasticApiKey;
    public RestTemplate restClient;

    public ElasticAgentConnector(String apiKey) {
        restClient = new RestTemplate();
        this.elasticApiKey = apiKey;
    }

    public String sendAndReceive(String m) {
        Map<String, Object> payload = Map.of("agent_id", "govware-agent",
                "input", m);
        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        headers.set("Authorization","ApiKey " + elasticApiKey);
        headers.set("kbn-xsrf", "true");


        ResponseEntity<Map<String, Object>> res = restClient.exchange(URI.create(elasticAgentBaseUrl), HttpMethod.POST, new HttpEntity<>(payload, headers), new ParameterizedTypeReference<Map<String, Object>>(){});
        return ((Map<String, String>) res.getBody().get("response")).get("message");

    }

}