package com.elastic.hephaestus.connector;

import com.twilio.Twilio;
import com.twilio.rest.api.v2010.account.Message;
import com.twilio.type.PhoneNumber;

public class WhatsAppConnector {
    private final PhoneNumber twilio;

    public WhatsAppConnector(String apiKey, String accountSid, String accountPhone) {
        Twilio.init(accountSid, apiKey);
        twilio = new PhoneNumber(accountPhone);
    }

    public void sendMessageToUser(String u, String m) throws InterruptedException {
        PhoneNumber user = new PhoneNumber(u);
        if (m.length() > 1600) {
            for (int i = 0; i < m.length(); i+=500) {
                String sub = m.substring(i, Math.min(i+500, m.length() - 1));
                Message subMessage = Message.creator(user, twilio, sub).create();
                System.out.println("sent " + subMessage.getSid());
                Thread.sleep(500L);
            }
        } else {
            Message message = Message.creator(user, twilio, m).create();
            System.out.println("sent " + message.getSid());
        }

    }
}