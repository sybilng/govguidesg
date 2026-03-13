package com.elastic.hephaestus.controller;

import com.elastic.hephaestus.connector.ElasticAgentConnector;
import com.elastic.hephaestus.connector.WhatsAppConnector;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
public class WebHookController {

    WhatsAppConnector whatsAppConnector;
    ElasticAgentConnector agent;

    public WebHookController(WhatsAppConnector w, ElasticAgentConnector e) {
        this.whatsAppConnector = w;
        this.agent = e;
    }

    @PostMapping("/receive")
    public void forwardMessageToElastic(HttpServletRequest request) throws Exception {
        String userMessage = String.join(" ", request.getParameterMap().get("Body"));
        System.out.println("received " + userMessage + " from user -> sending to elastic");
        String responseMessage = agent.sendAndReceive(userMessage);
        System.out.println("received response from elastic -> sending to user");
        whatsAppConnector.sendMessageToUser(request.getParameterMap().get("From")[0], responseMessage);
    }
}
