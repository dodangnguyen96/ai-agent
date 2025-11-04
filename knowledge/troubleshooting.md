# Troubleshooting Knowledge Base

## Activation Flow
- **Symptom:** `[serial] Activation completed at step 4` but device status still inactive  
- **Root Cause:** Activation-service lost the final Kafka event due to message timeout.  
- **Workaround:** Restart the activation-service pod and trigger a device re-sync via Kafka.

---

## WLAN Policy Error
- **Symptom:** `[serial] WLAN policy push failed due to cert mismatch`  
- **Root Cause:** Certificate CN mismatch between the access point and the WLAN controller.  
- **Workaround:** Regenerate the WLAN certificate for the AP, update the controller trust store, and redeploy the WLAN policy.

---

## LAN Connection Issues
- **Symptom:** `[serial] LAN connected, IP=10.0.x.x` but device fails to maintain connectivity.  
- **Root Cause:** DHCP renewal failures or VLAN misconfiguration in lan-service.  
- **Workaround:** Restart the LAN pod, verify VLAN tagging and DHCP lease renewal.

---

## Kafka Policy Error
- **Symptom:** `[serial] status=policy_error at HH:MM:SS`  
- **Root Cause:** Kafka consumer failed to deserialize policy update message due to schema mismatch.  
- **Workaround:** Re-sync policy schema with Kafka topic and restart kafka-service consumer group.
