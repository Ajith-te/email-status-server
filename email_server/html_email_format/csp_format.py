
# <<< -------------------------------------------------------------------- CSP code creation mail to ( Agent, Head )--------------------------------------------------------------->>>

def csp_created_email_agent(data):
    csp_code = data.get('csp_code', '')
    bank_name = data.get('bank_name', '')
    agent_name = data.get('agent_name', '')
    agent_code = data.get('agent_code', '')
    html_body = f"""
        <html>
            <body>
                <p>Dear {agent_name},</p>
                <p>This is to inform successfully created the Your CSP code for the following agent:
                    <br><b>Agent Name: {agent_name}
                    <br><b>Agent Code: {agent_code}
                    <br><b>CSP Code: {csp_code}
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


def csp_created_email_head(data, head_name):
    csp_code = data.get('csp_code', '')
    bank_name = data.get('bank_name', '')
    agent_name = data.get('agent_name', '')
    agent_code = data.get('agent_code', '')
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the operations team has successfully created the CSP code for the following agent:
                    <br><b>Agent Name: {agent_name}
                    <br><b>Agent Code: {agent_code}
                    <br><b>CSP Code: {csp_code}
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


# <<< -------------------------------------------------------------------- CSP code activation mail ( Agent, Head ) --------------------------------------------------------------->>>

def csp_activated_email_agent(data):
    csp_code = data.get('csp_code', '')
    bank_name = data.get('bank_name', '')
    agent_name = data.get('agent_name', '')
    html_body = f"""
        <html>
            <body>
                <p>Dear {agent_name},</p>
                <p>We are pleased to inform you that your CSP code has been successfully created and activated.
                    <br><b>CSP Code: {csp_code}
                    <br><b>Bank Name: {bank_name}
                </p>
                <p>You can now proceed with your activities and access all related services of {bank_name} using your CSP code.
                    <br>Thank you for your cooperation and patience during this process.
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


def csp_activated_email_head(data, head_name):
    csp_code = data.get('csp_code', '')
    bank_name = data.get('bank_name', '')
    agent_name = data.get('agent_name', '')
    agent_code = data.get('agent_code', '')

    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>This is to inform you that the Operations team has successfully activated the CSP code for the following agent:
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

# <<< -------------------------------------------------------------------- Terminal-Mapped ( Head ) ----------------------------------------------------------------->>>

def terminal_map_email_head(data, head_name):
    csp_code = data.get('csp_code', '')
    bank_name = data.get('bank_name', '')
    termina_id = data.get('termina_id', '')
    html_body = f"""
        <html>
            <body>
                <p>Dear {head_name},</p>
                <p>We are pleased to inform you that CSP code has been successfully mapped to the terminal.
                    <br><b>CSP Code: {csp_code}
                    <br><b>Bank Name: {bank_name}
                    <br><b>Terminal ID: {termina_id}
                </p>
                <p>You can now proceed with your activities and access all related services of {bank_name} using your CSP code.
                    <br>Thank you for your cooperation and patience during this process.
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


# <<< -------------------------------------------------------------------- CSP code activation mail ( call center, Training Team ) --------------------------------------------------------------->>>
def csp_active_email_call_center(agent_name, agent_code, agent_email, agent_mobile, location, onboarding_date):

    html_body = f"""
        <html>
            <body>
                <p>Dear Call Center Team,</p>

                <p>We are pleased to inform you that a new agent has been successfully onboarded.</p>

                <p><b>Agent Details:</b></p>
                    <ul>
                        <li><b>Agent Name: {agent_name}</b></li>
                        <li><b>Agent ID: {agent_code}</b></li>
                        <li><b>Mobile No: {agent_mobile}</b></li>
                        <li><b>Email Address: {agent_email}</b></li>
                        <li><b>Location: {location}</b></li>
                        <li><b>Date of Onboarding: {onboarding_date}</b></li>
                    </ul>

                <p>
                    Please initiate a welcome call to the agent and provide necessary guidance on the next steps, 
                    including system access, transaction processes, and support channels.  
                    <br>For any further details, feel free to reach out.
                </p>

                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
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


def csp_active_email_training_team (agent_name, agent_code, agent_email, agent_mobile, location, onboarding_date):
    html_body = f"""
        <html>
            <body>
                <p>Dear Training Team,</p>
                <p>A new agent has been onboarded and requires training as part of the induction process.
                <p><b>Agent Details:</b></p>
                    <ul>
                        <li><b>Agent Name: {agent_name}</b></li>
                        <li><b>Agent ID: {agent_code}</b></li>
                        <li><b>Mobile No: {agent_mobile}</b></li>
                        <li><b>Email Address: {agent_email}</b></li>
                        <li><b>Location: {location}</b></li>
                        <li><b>Date of Onboarding: {onboarding_date}</b></li>
                    </ul>
                </p>
                <p>
                   Kindly ensure that the necessary training is scheduled and completed at the earliest. 
                </p>
                <p style="font-size: 11pt; font-family: Calibri, sans-serif; background-color: white !important; margin-top: 30px; margin-bottom: 20px; color: rgb(89, 35, 117);">
                    Best Regards,<br/>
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
