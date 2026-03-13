package com.elastic.hephaestus.config;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import com.elastic.hephaestus.connector.*;

@Configuration
public class HephaestusConfiguration {

    @Value("${elastic-api-key}")
    private String elasticApiKey;

    @Value("${twilio-api-key}")
    private String whatsAppKey;

    @Value("${twilio-account-sid}")
    private String twilioAccountSid;

    @Value("${account-phone}")
    private String accountPhone;


    @Bean
    public WhatsAppConnector whatsAppConnector() {
        return new WhatsAppConnector(whatsAppKey, twilioAccountSid, accountPhone);
    }

    @Bean
    public ElasticAgentConnector agentConnector() {
        return new ElasticAgentConnector(elasticApiKey);
    }


}
