package com.rayen.games.service;

public interface EmailService {
    void sendEmail(String to, String subject, String text);
}
