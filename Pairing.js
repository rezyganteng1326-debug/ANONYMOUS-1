import { makeWASocket, useMultiFileAuthState, fetchLatestBaileysVersion } from '@whiskeysockets/baileys';
import pino from 'pino';

const TARGET = process.argv[2] || '6281234567890';
const TOTAL_REPORT = parseInt(process.argv[3]) || 100;
const BOT_COUNT = parseInt(process.argv[4]) || 1;

console.log(`🔥 SPAM REPORT WA - PAIRING CODE`);
console.log(`📱 Target: ${TARGET}`);
console.log(`📊 Total Report: ${TOTAL_REPORT}`);
console.log(`🤖 Jumlah Bot: ${BOT_COUNT}`);
console.log(`====================================\n`);

// 🔥 GANTI DENGAN NOMOR WHATSAPP ASLI LU!
const phoneNumbers = [
    '6283167942095',  // BOT 1 - NOMOR LU
    '6289525408623',  // BOT 2 - NOMOR KEDUA (KALO ADA)
];

async function createBot(botId, phoneNumber) {
    console.log(`\n🤖 Bot ${botId} starting...`);
    console.log(`📱 Nomor: ${phoneNumber}`);
    
    try {
        const { state, saveCreds } = await useMultiFileAuthState(`auth_${botId}`);
        const { version } = await fetchLatestBaileysVersion();
        
        const conn = makeWASocket({
            logger: pino({ level: 'silent' }),
            auth: state,
            browser: ['Chrome', 'Windows', '10.0'],
            version,
            printQRInTerminal: false,
        });

        // 🔥 MINTA PAIRING CODE
        const code = await conn.requestPairingCode(phoneNumber);
        console.log(`📱 BOT ${botId} - PAIRING CODE: ${code}`);
        console.log(`📌 Masukkan kode di WhatsApp Settings > Perangkat Tertaut > Tautkan Perangkat > Kode 8 Digit`);
        console.log(`====================================`);

        async function sendReport(jid) {
            try {
                await conn.sendMessage(jid, {
                    text: `🚨 *LAPORAN SPAM!* 🤖 Bot ${botId}\n\n` +
                          'Nomor ini melakukan spam massal!\n' +
                          'Mohon segera ditindaklanjuti.\n\n' +
                          '📌 *Bukti:*\n' +
                          '• Pesan berulang\n' +
                          '• Konten tidak relevan\n' +
                          '• Gangguan pengguna lain\n\n' +
                          '🙏 *Terima kasih WhatsApp Team*'
                });
                return true;
            } catch (e) {
                return false;
            }
        }

        return new Promise((resolve) => {
            conn.ev.on('connection.update', async (update) => {
                if (update.connection === 'open') {
                    console.log(`✅ Bot ${botId} Connected!`);
                    let s = 0, f = 0;
                    for (let i = 1; i <= TOTAL_REPORT; i++) {
                        const status = await sendReport(TARGET + '@s.whatsapp.net');
                        status ? s++ : f++;
                        console.log(`${status ? '✅' : '❌'} Bot ${botId} | ${i}/${TOTAL_REPORT}`);
                        await new Promise(r => setTimeout(r, 1000));
                    }
                    console.log(`✅ Bot ${botId} Done! (S:${s} F:${f})`);
                    conn.ws.close();
                    resolve({ success: s, failed: f });
                }
            });
        });

    } catch (e) {
        console.log(`❌ Bot ${botId} - Error: ${e.message}`);
        return { success: 0, failed: 0 };
    }
}

// 🔥 JALANKAN BOT
const botPromises = [];
for (let i = 1; i <= BOT_COUNT; i++) {
    botPromises.push(createBot(i, phoneNumbers[i - 1]));
}

const results = await Promise.all(botPromises);
const totalSuccess = results.reduce((acc, r) => acc + r.success, 0);
const totalFailed = results.reduce((acc, r) => acc + r.failed, 0);

console.log(`\n✅ SEMUA BOT SELESAI!`);
console.log(`📱 Target: ${TARGET}`);
console.log(`✅ Sukses: ${totalSuccess}`);
console.log(`❌ Gagal: ${totalFailed}`);
console.log(`💀 Status: Terlapor!`);
process.exit(0);
