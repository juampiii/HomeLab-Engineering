"""Read-only MCP stdio probe. Example: python probe.py -- ssh -T ..."""
import asyncio
import json
import sys


async def probe(command):
    process = await asyncio.create_subprocess_exec(*command, stdin=asyncio.subprocess.PIPE,
                                                   stdout=asyncio.subprocess.PIPE)
    async def request(ident, method, params):
        message = {'jsonrpc': '2.0', 'id': ident, 'method': method, 'params': params}
        process.stdin.write((json.dumps(message) + '\n').encode())
        await process.stdin.drain()
        response = json.loads(await asyncio.wait_for(process.stdout.readline(), 15))
        assert response.get('id') == ident and 'result' in response, 'Unexpected MCP response'
        assert not response['result'].get('isError'), 'MCP tool failed'
        return response['result']
    try:
        initialized = await request(1, 'initialize', {'protocolVersion': '2025-11-25',
                                    'capabilities': {}, 'clientInfo': {'name': 'homelab-probe', 'version': '1'}})
        assert initialized['protocolVersion'] == '2025-11-25'
        process.stdin.write(b'{"jsonrpc":"2.0","method":"notifications/initialized"}\n')
        tools = await request(2, 'tools/list', {})
        assert 'app_list' in {tool['name'] for tool in tools['tools']}
        await request(3, 'tools/call', {'name': 'app_list', 'arguments': {}})
        print(f"MCP stdio OK: initialize, tools/list ({len(tools['tools'])}), app_list. No mutation requested.")
    finally:
        process.stdin.close()
        try:
            await asyncio.wait_for(process.wait(), 5)
        except asyncio.TimeoutError:
            process.kill()
            await process.wait()


if __name__ == '__main__':
    command = sys.argv[1:]
    if command[:1] == ['--']:
        command = command[1:]
    if not command:
        raise SystemExit('Usage: python probe.py -- ssh -T ...')
    asyncio.run(probe(command))
