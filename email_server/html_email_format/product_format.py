
#<---------------------------------------------------- Sign On PayMent-Part  ------------------------------------------------->

def Sign_on_payment_email_head(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the Operations team has approved the KYC of the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


def Sign_on_payment_email_agent(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the Operations team has approved the KYC of the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


# << ------------------------------------------- Agent Code creation ( Agent , Head )------------------------------------------------->>

def agent_code_creation_html_head(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you agent code creation the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


def agent_code_creation_html_agent(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you agent code is created:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


#<------------------------------------------------------- KYC-Html --------------------------------------------->

def kyc_pending_email_head(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that KYC pending of the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


def kyc_approved_email_head(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the Operations team has approved the KYC of the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


#<------------------------------------------------------- KYC-Html --------------------------------------------->

def kyc_approved_email_agent(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the Operations team has approved the KYC of the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


# kiosk request pending  ( tm/sh )
def kiosk_request_pendin_html_head(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you kiosk request is pending the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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

#<------------------------------------------------------- agent product request : pending  ( tm/sh ) ------------------------------------------------->

# agent product request : if pending reminder mail to ( tm/sh )
def agent_product_pending_html_head(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the agent product request is pending the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


# <<------------------------------------------- Agent product request is approved  (tm/sh/ops/, Agent ) --------------------------------------------->>

# agent product request: if approved mail to user tm/sh/ops/
def agent_product_approved_html_head(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the Operations team has approved the KYC of the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


# agent product request: if approved mail to user Agent
def agent_product_approved_html_agent(head_name, agent_name, agent_code):
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the Operations team has approved the KYC of the following agent:
                   <br><b>Agent Name: {agent_name}
                   <br><b>Agent Code: {agent_code}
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


#<------------------------------------------------------- Branding Pending Reminder ------------------------------------------------->
def branding_pending_reminder_html(name):
    html_body = f"""
        <html>
            <body>
                <p>Dear {name},</p>
                <p>This is a reminder that your branding is still pending. You can do either of the following:
                   <br><b>1.  Download the branding materials from the Finvesta Application, or
                   <br><b>2.  Place an order for branding through the Finvesta Application.
                </p>
                <p>
                   Please complete this at the earliest to ensure proper visibility and compliance with our branding standards.
                   If you have any questions or need assistance, our support team is here to help. Please contact Veda, our super-agent assistant, at +91 70422 00362.
                   <br>Thank you for your cooperation.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    FIA Global Team<br/>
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


def common_email_html(name, content):
    html_body = f"""
        <html>
            <body>
                <p>Dear {name},</p>
                <p>{content}</p>
                <p>
                  <br>Thank you for your cooperation.
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
                    FIA Global Team<br/>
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
