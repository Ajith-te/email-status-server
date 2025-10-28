
# <<< --------------------------------------------- Part Payment Scheduler part --------------------------------------------------------->>>

def reminder_part_payment_weekly_html_head(head_name, customer_details, payment_details):
    agent_name = customer_details.get("order_bill_name", "")
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform Agent {agent_name} 2nd installment is pending.
                   <br><b>Total Amount: {payment_details.get('total_amount', '')}
                   <br><b>Payment Type: {payment_details.get('payment_type', '')}
                   <br><b>Invoice Id: {payment_details.get('invoice_id', '')}
                </p>
                <p>
                   Please proceed with the necessary next steps and inform the agent accordingly.
                   <br>Thank you for your cooperation.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    Fia<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    
    return html_body


def reminder_payment_due_html_head(head_name, agent_name, payment_details, due_date):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform Agent {agent_name} 2nd installment is due on {due_date}.
                   <br><b>Total Amount: {payment_details.get('total_amount', '')}
                   <br><b>Payment Type: {payment_details.get('payment_type', '')}
                   <br><b>Invoice Id: {payment_details.get('invoice_id', '')}
                </p>
                <p>
                   After paid next steps and inform the agent accordingly.
                   <br>Thank you for your cooperation.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    Fia<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    return html_body


def reminder_payment_due_html_agent(agent_name, payment_details, due_date):
    html_body = f"""
        <html>
            <body>
                <p>Dear {agent_name},</p>
                <p>This is to inform your 2nd installment is due on {due_date}. Please make the payment promptly.
                   <br><b>Total Amount: {payment_details.get('total_amount', '')}
                   <br><b>Payment Type: {payment_details.get('payment_type', '')}
                   <br><b>Invoice Id: {payment_details.get('invoice_id', '')}
                   <br><b>Payment Url: {payment_details.get('url', '')}
                </p>
                <p>
                   After paid next steps and inform the agent accordingly.
                   <br>Thank you for your cooperation.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    Fia<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    
    return html_body


# <<< -------------------------------------------------------- CSP code Scheduler -part ----------------------------------------------------------->>>

def csp_creation_pending_html_head(data, head_name, bank_name):
    agent_name = data.get('first_name', '')
    agent_code = data.get('user_code', '')
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that Product CSP code creation is pending for the following agent:
                    <br><b>Agent Name: {agent_name}
                    <br><b>Agent Code: {agent_code}
                    <br><b>Bank Name: {bank_name}
                </p>
                <p>
                   Please proceed with the necessary next steps and inform the agent accordingly.
                   <br>Thank you for your cooperation.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    Fia<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    return html_body

def csp_activation_pending_html_head(data, head_name):
    csp_code = data.get('csp_code', '')
    bank_name = data.get('bank_name', '')
    agent_name = data.get('agent_name', '')
    agent_code = data.get('agent_code', '')

    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that CSP code activation is pending for the following agent:
                    <br><b>Agent Name: {agent_name}
                    <br><b>Agent Code: {agent_code}
                    <br><b>CSP Code: {csp_code}
                    <br><b>Bank Name: {bank_name}
                </p>
                <p>Please proceed with any necessary next steps and update the agent accordingly.
                    <br>Thank you for your attention to this matter.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    FIA<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    return html_body


# <<<----------------------------------------------- Partner - Agreement  ------------------------------------------------------->>>
def PARTNER_AGREEMENT_EXPIRY_DATA_HTML(head_name, data):
    partner_agreement_bank_name = data.get('partner_name')
    agreement_name = data.get('agreement_name')
    agreement_date = data.get('date_of_agreement')
    renew_date = data.get('renew_date')
    partner_agreement_expiry_date = data.get('expiry_date')
   
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is an reminder that our agreement with {partner_agreement_bank_name} is approaching its expiration. Below are the key details for your reference:
                    <ul>
                    <li><b>Agreement Name: {agreement_name}</li>
                    <li><b>Agreement Date: {agreement_date}</li>
                    <li><b>Agreement Expiry Date: {partner_agreement_expiry_date}</li>
                    <li><b>Renewal Due Date: {renew_date}</li>
                    </ul>
                </p>
                <br>To ensure seamless continuity and compliance, please review the agreement and initiate the renewal process at your earliest convenience.
                <br>Thank you for your prompt attention to this matter.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    FIA GLOBAL team<br/>
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 15px;">
                    <b>
                        <span style="color: rgb(104, 139, 42) !important; font-size: 12pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Go Green. Keep it on the screen.&nbsp;</span>
                    </b>
                    <br>
                    <b>
                        <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">Disclaimer:</span>
                    </b>
                    <span style="color: black !important; font-size: 10pt; font-family: inherit; padding: 0px; border: 1pt none windowtext;">
                        This message, including any attachments, may include privileged, confidential and/or inside information. Any distribution or use of this communication by anyone other than the intended recipient is strictly prohibited and may be unlawful. If you are not the intended recipient, please notify the sender by replying to this message and then delete it from your system. Emails cannot be guaranteed to be secure or error-free as the message and any attachments could be intercepted, corrupted, lost, or amended. FIA Technology Services Private Ltd. does not accept liability for damage caused by this email or any attachments. 
                        Further please be informed that as per Company Security policy, we will never request you to disclose your Account Number, Credit and Debit Card Information, User ID, Personal Identification Number (PIN), Telephone Identification Number (TIN), Password, or any such information through e-mails or phone. Any e-mail or written communication received by you, which appears to have been sent from seeking your personal & confidential information, should not be answered but advised/informed to us.
                    </span>
                </p>
            </body>
        </html>"""
    return html_body

