"""Where buildings are kept. Upstash Redis when its keys are set, SQLite on a laptop, nothing on a server without keys."""
import json
import os
import sqlite3
import urllib.request

DAYS = 1825
CAS = "if (redis.call('GET',KEYS[1]) or '')==ARGV[1] then redis.call('SET',KEYS[1],ARGV[2],'EX',ARGV[3]) return 1 end return 0"


class Redis:
    name = 'redis'

    def __init__(self, url, token):
        self.url, self.token = url.rstrip('/'), token

    def cmd(self, *a):
        req = urllib.request.Request(self.url, json.dumps(a).encode(),
                                     {'Authorization': 'Bearer ' + self.token, 'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=8) as r:
            return json.loads(r.read())['result']

    def get(self, k):
        return self.cmd('GET', 'vachan:' + k)

    def swap(self, k, old, new):
        return self.cmd('EVAL', CAS, 1, 'vachan:' + k, old or '', new, DAYS * 86400) == 1

    def hit(self, k, secs):
        n = self.cmd('INCR', 'vachan:hit:' + k)
        if n == 1:
            self.cmd('EXPIRE', 'vachan:hit:' + k, secs)
        return n


class Lite:
    name = 'sqlite'

    def __init__(self, path):
        self.path = path
        d = self.db()
        d.execute('create table if not exists kv(k text primary key, v text)')
        d.close()

    def db(self):
        return sqlite3.connect(self.path, timeout=8, isolation_level=None)

    def get(self, k):
        d = self.db()
        try:
            r = d.execute('select v from kv where k=?', (k,)).fetchone()
            return r[0] if r else None
        finally:
            d.close()

    def swap(self, k, old, new):
        d = self.db()
        try:
            if old is None:
                return d.execute('insert or ignore into kv values(?,?)', (k, new)).rowcount == 1
            return d.execute('update kv set v=? where k=? and v=?', (new, k, old)).rowcount == 1
        finally:
            d.close()

    def hit(self, k, secs):
        return 0


def open_store():
    env = os.environ
    url = env.get('UPSTASH_REDIS_REST_URL') or env.get('KV_REST_API_URL')
    tok = env.get('UPSTASH_REDIS_REST_TOKEN') or env.get('KV_REST_API_TOKEN')
    if url and tok:
        return Redis(url, tok)
    if env.get('VERCEL'):
        return None
    return Lite(env.get('VACHAN_DB', 'vachan.db'))
